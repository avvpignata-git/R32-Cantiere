use craft_atomic::{NewFilePermissions,WriteOptions};
use std::fs::{self, File};
use std::io::{self,Read,Write};
use std::path::PathBuf;
use std::sync::mpsc::{channel,Receiver,Sender};
use std::time::{Duration,SystemTime,UNIX_EPOCH};

fn framed(seq: u64, byte: char) -> Vec<u8> {
    format!(r#"{{"generation":{seq},"content":"{}"}}"#,byte.to_string().repeat(131_072)).into_bytes()
}
struct Temp(PathBuf);
impl Temp {
    fn new() -> io::Result<Self> {
        let n=SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos();
        let p=std::env::temp_dir().join(format!("r33-frame-{}-{n}",std::process::id()));
        fs::create_dir(&p)?;
        Ok(Self(p))
    }
}
impl Drop for Temp {
    fn drop(&mut self) { let _=fs::remove_dir_all(&self.0); }
}

fn writes_in_halves(f:&mut File, data:&[u8], ready: Sender<()>, go: Receiver<()>) -> io::Result<()> {
    let n=data.len()/2;
    f.write_all(&data[..n])?;
    f.flush()?;
    ready.send(()).map_err(io::Error::other)?;
    go.recv_timeout(Duration::from_secs(10)).map_err(io::Error::other)?;
    f.write_all(&data[n..])
}

#[test]
#[cfg(unix)]
fn readers_only_see_complete_snapshot_and_open_reader_keeps_old_generation() -> io::Result<()> {
    let d=Temp::new()?;
    let old=framed(1,'A');
    let new=framed(2,'B');
    for atomic in [false,true] {
        let path=d.0.join(if atomic {"frame-atomic.json"} else {"frame-direct.json"});
        let p=WriteOptions::default().with_new_file_permissions(NewFilePermissions::Private);
        p.atomic_write(&path,&old)?;
        let mut open_reader=File::open(&path)?;
        let (ready_tx,ready_rx)=channel();
        let (go_tx,go_rx)=channel();
        std::thread::scope(|s| -> io::Result<()> {
            let worker=s.spawn(|| -> io::Result<()> {
                if atomic {
                    p.atomic_write_with(&path,|f| writes_in_halves(f,&new,ready_tx,go_rx))
                } else {
                    writes_in_halves(&mut File::create(&path)?,&new,ready_tx,go_rx)
                }
            });
            ready_rx.recv_timeout(Duration::from_secs(10)).map_err(io::Error::other)?;
            let during=fs::read(&path)?;
            go_tx.send(()).map_err(io::Error::other)?;
            worker.join().expect("writer thread did not panic")?;
            if atomic {
                assert_eq!(during,old);
            } else {
                assert_eq!(during,new[..new.len()/2]); // closing quote/object are not present
            }
            assert_eq!(fs::read(&path)?,new);
            let mut reader_bytes=vec![];
            open_reader.read_to_end(&mut reader_bytes)?;
            assert_eq!(&reader_bytes,if atomic {&old} else {&new});
            Ok(())
        })?;
    }
    Ok(())
}

#[test]
#[cfg(unix)]
fn child_staged_snapshot() -> io::Result<()> {
    let Some(path)=std::env::var_os("R33_CHILD_TARGET") else { return Ok(()); };
    let path=PathBuf::from(path);
    let signal=path.with_extension("stage-ready");
    let new=framed(2,'B');
    let write_partial=|f: &mut File| -> io::Result<()> {
        f.write_all(&new[..new.len()/2])?;
        f.sync_all()?;
        fs::write(&signal,b"ready")?;
        loop { std::thread::sleep(Duration::from_secs(1)); }
    };
    if std::env::var_os("R33_CHILD_ATOMIC").is_some() {
        WriteOptions::default().with_new_file_permissions(NewFilePermissions::Private)
            .atomic_write_with(&path,write_partial)
    } else {
        write_partial(&mut File::create(path)?)
    }
}

#[test]
#[cfg(unix)]
fn forced_process_exit_before_rename_keeps_previous_generation() -> io::Result<()> {
    use std::process::{Child,Command,Stdio};
    use std::time::Instant;
    struct Reap(Child);
    impl Drop for Reap {
        fn drop(&mut self) { let _=self.0.kill(); let _=self.0.wait(); }
    }
    let d=Temp::new()?;
    let old=framed(1,'A');
    let new=framed(2,'B');
    for atomic in [false,true] {
        let path=d.0.join(if atomic {"kill-atomic.json"} else {"kill-direct.json"});
        WriteOptions::default().with_new_file_permissions(NewFilePermissions::Private).atomic_write(&path,&old)?;
        let mut cmd=Command::new(std::env::current_exe()?);
        cmd.arg("--exact").arg("child_staged_snapshot").env("R33_CHILD_TARGET",&path)
            .env_remove("R33_CHILD_ATOMIC").stdout(Stdio::null()).stderr(Stdio::null());
        if atomic { cmd.env("R33_CHILD_ATOMIC","1"); }
        let mut child=Reap(cmd.spawn()?);
        let deadline=Instant::now()+Duration::from_secs(10);
        let ready=path.with_extension("stage-ready");
        while !ready.exists() {
            if let Some(exit)=child.0.try_wait()? {
                return Err(io::Error::other(format!("child exited before staging: {exit}")));
            }
            if Instant::now()>=deadline {return Err(io::Error::other("staging marker timeout"));}
            std::thread::sleep(Duration::from_millis(10));
        }
        child.0.kill()?;
        assert!(!child.0.wait()?.success());
        let published=fs::read(&path)?;
        if atomic {
            assert_eq!(published,old);
            let counts=craft_atomic::sweep_temp_files(&d.0,Duration::ZERO)?;
            println!("stale_staging_files_removed={counts}");
            assert_eq!(counts,1);
            assert_eq!(fs::read(&path)?,old);
        } else {
            assert_eq!(published,new[..new.len()/2]);
        }
    }
    Ok(())
}
