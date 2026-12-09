#[path="t16_guard.rs"]
mod admission;
use admission::{publish,LIMIT};
use std::{io::{self, Read},path::PathBuf};
fn run() -> io::Result<()> {
    let mut args=std::env::args_os().skip(1);
    let path=args.next().map(PathBuf::from)
        .filter(|_|args.next().is_none())
        .ok_or_else(||io::Error::new(io::ErrorKind::InvalidInput,"usage: r33-snapshot PATH < snapshot.json"))?;
    let mut buffer=Vec::new();
    io::stdin().lock().take((LIMIT+1) as u64).read_to_end(&mut buffer)?;
    publish(&path,&buffer)
}
fn main() -> std::process::ExitCode {
    use std::process::ExitCode;
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) if matches!(e.kind(),io::ErrorKind::InvalidInput|io::ErrorKind::InvalidData) => {
            eprintln!("Snapshot rejected: {e}");
            ExitCode::from(2)
        },
        Err(e) => {
            eprintln!("Snapshot not published: {e}");
            ExitCode::from(1)
        }
    }
}
