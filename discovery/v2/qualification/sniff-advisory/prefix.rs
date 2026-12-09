use std::{fs::File, io::Read};
use craft_sniff::{identify, HEAD};

// Lab runner: output a suggestion and its byte budget; no dispatch or file parser.
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let path = std::env::args_os().nth(1).ok_or("missing fixture path")?;
    let mut buffer = Vec::with_capacity(HEAD);
    File::open(path)?.take(HEAD as u64).read_to_end(&mut buffer)?;
    match identify(&buffer) {
        Some(hint) => print!("{hint:?}"),
        None => print!("None"),
    }
    println!("\t{}", buffer.len());
    Ok(())
}
