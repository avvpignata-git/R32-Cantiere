use std::{fs,path::Path};
fn main() {
    let source=std::env::args_os().nth(1).expect("fixture directory");
    let source=Path::new(&source);
    let list=fs::read_to_string(source.join("cases.txt")).unwrap();
    let enc=tiktoken_rs::o200k_base().unwrap();
    for id in list.lines() {
        assert!(!id.is_empty() && id.bytes().all(|b| b.is_ascii_lowercase()||b.is_ascii_digit()||b==b'-'));
        let text=fs::read_to_string(source.join(format!("{id}.txt"))).unwrap();
        let tokens=enc.encode_ordinary(&text);
        assert_eq!(enc.decode_bytes(&tokens).unwrap(),text.as_bytes());
        print!("{id}\t{}\t{}\t",text.len(),tokens.len());
        for (i,t) in tokens.iter().enumerate(){if i>0 {print!(",");} print!("{t}");}
        println!();
    }
}
