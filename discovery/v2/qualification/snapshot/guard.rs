// Experimental envelope for synthetic fixtures only, not the R33 Frame schema.
use craft_atomic::{NewFilePermissions,WriteOptions};
use serde::Deserialize;
use std::{io,path::Path};

pub(crate) const LIMIT: usize = 1024 * 1024;
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Envelope { schema_version: u32, generation: u64, content: String }

pub(crate) fn publish(path:&Path, bytes:&[u8]) -> io::Result<()> {
    if bytes.len()>LIMIT { return Err(io::Error::new(io::ErrorKind::InvalidData,"oversize snapshot")); }
    let frame:Envelope=serde_json::from_slice(bytes).map_err(|e|io::Error::new(io::ErrorKind::InvalidData,e))?;
    if frame.schema_version!=1 || frame.generation==0 || frame.content.trim().is_empty() {
        return Err(io::Error::new(io::ErrorKind::InvalidData,"invalid synthetic envelope"));
    }
    WriteOptions::default().with_new_file_permissions(NewFilePermissions::Private).atomic_write(path,bytes)
}

#[test]
#[cfg(unix)]
fn rejects_bad_snapshots_without_replacing_last_valid_one() -> io::Result<()> {
    use std::{fs,os::unix::fs::PermissionsExt,time::{SystemTime,UNIX_EPOCH}};
    let ns=SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos();
    let dir=std::env::temp_dir().join(format!("r33-guard-{}-{ns}",std::process::id()));
    fs::create_dir(&dir)?;
    struct Cleanup(std::path::PathBuf);
    impl Drop for Cleanup { fn drop(&mut self) { let _=fs::remove_dir_all(&self.0); } }
    let dir=Cleanup(dir);
    let path=dir.0.join("frame.json");
    let old=br#"{"schema_version":1,"generation":1,"content":"prima"}"#;
    let new=br#"{"schema_version":1,"generation":2,"content":"dopo"}"#;
    let large=vec![b' ';LIMIT+1];
    let bad:&[&[u8]]=&[
        &old[..old.len()-1],
        br#"{"schema_version":1,"generation":1,"generation":2,"content":"dup"}"#,
        br#"{"schema_version":2,"generation":2,"content":"unknown version"}"#,
        br#"{"schema_version":1,"generation":2,"content":" ","unexpected":true}"#,
        br#"{"schema_version":1,"generation":2,"content":" "}"#,
        br#"{"schema_version":1,"generation":0,"content":"bad generation"}"#,
        br#"{"schema_version":1,"generation":2,"content":"#,
        &large,
    ];
    publish(&path,old)?;
    assert_eq!(fs::metadata(&path)?.permissions().mode() & 0o077,0);
    for incoming in bad {
        assert_eq!(publish(&path,incoming).unwrap_err().kind(),io::ErrorKind::InvalidData);
        assert_eq!(fs::read(&path)?,old);
    }
    publish(&path,new)?;
    assert_eq!(fs::read(&path)?,new);
    Ok(())
}
