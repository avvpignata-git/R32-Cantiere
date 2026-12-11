// R33: extract synthetic CMS payload bytes without making a trust judgment.
use craft_ber::signed_content;
use std::{env, fs, io::{self, Read, Write}};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let path = env::args_os().nth(1).ok_or("fixture required")?;
    let mut buffer = Vec::new();
    fs::File::open(path)?.take(65_537).read_to_end(&mut buffer)?;
    if buffer.len() > 65_536 { return Err("fixture too large".into()); }
    let bytes = signed_content(&buffer).ok_or("unsupported CMS fixture")?;
    io::stdout().write_all(&bytes)?;
    Ok(())
}
