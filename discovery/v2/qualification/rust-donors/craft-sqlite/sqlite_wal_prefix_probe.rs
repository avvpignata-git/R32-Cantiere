// R33 laboratory probe for the upstream scanner; never opens a live snapshot.
use craft_sqlite::wal::committed_prefix_len;
use std::{env, fs, io::{Read, Error}};

fn small_file(path: &str) -> Result<Vec<u8>, Error> {
    let mut bytes = Vec::new();
    fs::File::open(path)?.take(65_537).read_to_end(&mut bytes)?;
    if bytes.len() > 65_536 { return Err(Error::other("fixture-limit")); }
    Ok(bytes)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let args: Vec<_> = env::args().collect();
    if args.len() != 3 { return Err("fixture-paths".into()); }
    println!("{}", committed_prefix_len(&small_file(&args[1])?, &small_file(&args[2])?)?);
    Ok(())
}
