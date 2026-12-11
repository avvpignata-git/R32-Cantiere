// Laboratory: an inventory is not a document reader. Inputs are synthetic
// facts derived by the fixture runner, not a format for external packages.
#[path = "opc_names.rs"]
mod opc;
use std::io::{self, Read};

fn present_part<'a>(declarations: &[(&str, &str, &str)], entries: &'a [&str]) -> Result<&'a str, &'static str> {
    let mut matching = declarations.iter().filter(|(kind, _, _)| *kind == "footnotes");
    let Some((_, mode, target)) = matching.next() else {
        return Err("no-declaration");
    };
    if matching.next().is_some() {
        return Err("ambiguous-declaration");
    }
    if *mode != "Internal" {
        return Err("not-internal");
    }
    let key = opc::normalize(&opc::resolve(opc::dir_of("word/document.xml"), target));
    let mut matches = entries.iter().filter(|name| opc::normalize(name) == key);
    let Some(first) = matches.next() else { return Err("missing-part") };
    if matches.next().is_some() {
        return Err("ambiguous-part");
    }
    Ok(first)
}

fn main() -> Result<(), &'static str> {
    let mut facts = String::new();
    io::stdin().lock().take(8193).read_to_string(&mut facts).map_err(|_| "invalid-facts")?;
    if facts.len() > 8192 { return Err("too-many-bytes") }
    let mut declarations = Vec::new();
    let mut entries = Vec::new();
    for line in facts.lines() {
        let row: Vec<_> = line.split('\t').collect();
        match row.as_slice() {
            ["D", kind, mode, target] => declarations.push((*kind, *mode, *target)),
            ["P", name] => entries.push(*name),
            _ => return Err("invalid-row"),
        }
    }
    match present_part(&declarations, &entries) {
        Ok(name) => println!("present\t{name}"),
        Err(reason) => println!("{reason}"),
    }
    Ok(())
}
