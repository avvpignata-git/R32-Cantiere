use std::io::{self,Write};
use std::time::{Instant, SystemTime,UNIX_EPOCH};

#[test]
fn replacement_and_failed_write_against_reference() -> io::Result<()> {
    let dir=std::env::temp_dir().join(format!("t16-atomic-{}-{}",std::process::id(),SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos()));
    std::fs::create_dir(&dir)?;
    let target=dir.join("current");
    let reference=dir.join("reference");
    std::fs::write(&target,b"old")?;
    let failed=craft_atomic::atomic_write_with(&target,|f|{
        f.write_all(b"partial")?; Err(io::Error::other("synthetic write abort"))
    });
    assert!(failed.is_err());
    assert_eq!(std::fs::read(&target)?,b"old");
    let f=dir.join("reference.tmp");
    let mut baseline=std::fs::File::create(&f)?;
    baseline.write_all(b"new")?;
    baseline.sync_all()?;
    std::fs::rename(f,&reference)?;
    craft_atomic::atomic_write(&target,b"new")?;
    assert_eq!(std::fs::read(&target)?,std::fs::read(&reference)?);
    let time=Instant::now();
    for _ in 0..50 { craft_atomic::atomic_write(&target,&[65;4096])?; }
    println!("atomic_4k_n=50 wall_ns={}",time.elapsed().as_nanos());
    std::fs::remove_dir_all(&dir)?;
    Ok(())
}
