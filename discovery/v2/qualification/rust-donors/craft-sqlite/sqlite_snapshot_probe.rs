// R33 differential probe for one controlled SQLite root leaf; not a DB reader.
use craft_sqlite::{PayloadKind, btree_cell_offset, decode_signed_be_int, local_payload_len,
                   parse_btree_page_header, read_varint, split_record};
use std::{env, fs};

fn take_varint<'a>(input: &mut &'a [u8]) -> Result<u64, &'static str> {
    let (n, used) = read_varint(input).map_err(|_| "varint")?;
    *input = input.get(used..).ok_or("varint-range")?;
    Ok(n)
}

fn hex(payload: &[u8]) -> String {
    payload.iter().map(|b| format!("{b:02x}")).collect()
}

fn run(data: &[u8], root: usize) -> Result<Vec<String>, &'static str> {
    let size = 512usize;
    if data.get(..16) != Some(b"SQLite format 3\0")
        || data.get(16..18) != Some(&[2,0]) || data.get(20) != Some(&0)
        || data.len() % size != 0 || data.len() > size*64 || root < 2 {
        return Err("unsupported-fixture");
    }
    let off = (root-1).checked_mul(size).ok_or("page-index")?;
    let end = off.checked_add(size).ok_or("page-index")?;
    let page = data.get(off..end).ok_or("missing-page")?;
    let head = parse_btree_page_header(page, false).map_err(|_| "page-header")?;
    if head.kind != 13 || head.cells > 32 { return Err("not-small-leaf"); }
    let mut output = Vec::new();
    for i in 0..head.cells {
        let start = btree_cell_offset(page, &head, i).map_err(|_| "pointer")?;
        let mut cell = page.get(start..).ok_or("cell")?;
        let length = take_varint(&mut cell)?;
        let id = take_varint(&mut cell)? as i64;
        if u64::from(local_payload_len(512, length, PayloadKind::TableLeaf).ok_or("usable")?) != length {
            return Err("overflow-unsupported");
        }
        let payload = cell.get(..usize::try_from(length).map_err(|_| "length")?).ok_or("short-cell")?;
        let (mut types, mut rest) = split_record(payload).map_err(|_| "record")?;
        let mut line = format!("{id}");
        let mut count = 0;
        while !types.is_empty() {
            count += 1;
            let serial = take_varint(&mut types)?;
            let len = match serial {
                0 | 8 | 9 => 0,
                1..=4 => serial,
                5 => 6, 6 => 8,
                12.. => (serial-12)/2,
                _ => return Err("unsupported-type"),
            };
            let n = usize::try_from(len).map_err(|_| "field-size")?;
            let value = rest.get(..n).ok_or("field-range")?;
            rest = &rest[n..];
            let formatted = match serial {
                0 => "null".into(),
                1..=6 => format!("i:{}", decode_signed_be_int(value).map_err(|_| "integer")?),
                8 => "i:0".into(),
                9 => "i:1".into(),
                x if x % 2 == 0 => format!("b:{}", hex(value)),
                _ => {
                    std::str::from_utf8(value).map_err(|_| "utf8")?;
                    format!("t:{}", hex(value))
                }
            };
            line.push('\t'); line.push_str(&formatted);
        }
        if count != 3 || !rest.is_empty() { return Err("fixture-layout"); }
        output.push(line);
    }
    Ok(output)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let args: Vec<_> = env::args().collect();
    if args.len() != 3 || fs::metadata(&args[1])?.len() > 32768 { return Err("fixture-limit".into()); }
    let data = fs::read(&args[1])?;
    for line in run(&data, args[2].parse()?)? { println!("{line}"); }
    Ok(())
}
