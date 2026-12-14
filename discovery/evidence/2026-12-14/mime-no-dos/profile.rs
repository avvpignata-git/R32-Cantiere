use craft_mime::{parse,Limits};
const CAP:usize=65536;
fn scoped(input:&[u8])->Result<String,&'static str>{
    if input.len()>CAP {return Err("size")}
    let start=input.windows(4).position(|w|w==b"\r\n\r\n").ok_or("separator")?;
    let head=std::str::from_utf8(&input[..start]).map_err(|_|"header")?;
    let bytes=&input[start+4..];
    let mut names=std::collections::BTreeSet::new();
    let mut label=None;
    let mut transfer="7bit";
    for row in head.split("\r\n"){
        if row.is_empty() || row.as_bytes().iter().any(|b| !(32..127).contains(b)) {return Err("header")}
        let (key,value)=row.split_once(':').ok_or("header")?;
        let key=key.to_ascii_lowercase();
        let value=value.trim();
        if !names.insert(key.clone()){return Err("duplicate")}
        match key.as_str(){
            "subject" if !value.contains("=?")=>{},
            "mime-version" if value=="1.0"=>{},
            "content-transfer-encoding"=>{
                transfer=if value.eq_ignore_ascii_case("7bit"){"7bit"}else if value.eq_ignore_ascii_case("8bit"){"8bit"}else{return Err("transfer")};
            },
            "content-type"=>{
                let (kind,param)=value.split_once(';').ok_or("syntax")?;
                let (attr,value)=param.split_once('=').ok_or("syntax")?;
                if !kind.trim().eq_ignore_ascii_case("text/plain")|| !attr.trim().eq_ignore_ascii_case("charset"){return Err("syntax")}
                label=Some(value.trim().to_ascii_lowercase());
            },
            _=>return Err("out-of-profile"),
        }
    }
    let label=label.ok_or("charset")?;
    match label.as_str(){
        "utf-8"=>{std::str::from_utf8(bytes).map_err(|_|"text")?;},
        "us-ascii" if bytes.is_ascii()=>{},
        "iso-8859-1" if !bytes.iter().any(|b|(0x80..=0x9f).contains(b))=>{},
        "windows-1252" if !bytes.iter().any(|b|matches!(*b,0x81|0x8d|0x8f|0x90|0x9d))=>{},
        "us-ascii"|"iso-8859-1"|"windows-1252"=>return Err("text"),
        _=>return Err("charset"),
    }
    if transfer=="7bit"&&!bytes.is_ascii(){return Err("transfer")}
    let msg=parse(input,&Limits{max_input:CAP,max_decoded:CAP,..Limits::default()});
    if msg.truncated || msg.root.media_type()!="text/plain" || msg.root.content_type.get("charset").map(|x|x.to_ascii_lowercase())!=Some(label) || msg.root.data()!=bytes{return Err("parser")}
    Ok(msg.root.text())
}
fn eml(label:&str,transfer:&str,body:&[u8])->Vec<u8>{
    let mut raw=format!("MIME-Version: 1.0\r\nSubject: Caso inventato\r\nContent-Type: text/plain; charset={label}\r\nContent-Transfer-Encoding: {transfer}\r\n\r\n").into_bytes();
    raw.extend(body);
    raw
}
#[test]
fn common_equal_to_native_parser_and_explicit_literals(){
    for (label,wire,data,want) in [
        ("UTF-8","8bit","È a Torino.".as_bytes(),"È a Torino."),
        ("US-ASCII","7bit",b"La nota non risulta.","La nota non risulta."),
        ("iso-8859-1","8bit",b"in citt\xe0","in città"),
        ("windows-1252","8bit",b"ha versato \x80","ha versato €"),
    ]{
        let raw=eml(label,wire,data);
        let got=scoped(&raw).expect("common profile");
        assert_eq!(got,want);
        assert_eq!(got,parse(&raw,&Limits::default()).root.text());
    }
}
#[test]
fn encodings_are_refused_instead_of_guessed(){
    for label in ["IBM437","cp850","ibm-852","IBM866","unknown",""]{
        assert_eq!(scoped(&eml(label,"8bit",b"test\x94")),Err("charset"));
    }
    for (label,raw) in [("utf-8",b"\xff".as_slice()),("us-ascii",b"\x80"),("iso-8859-1",b"\x80"),("windows-1252",b"\x81")]{
        assert_eq!(scoped(&eml(label,"8bit",raw)),Err("text"));
    }
}
#[test]
fn reject_paths_not_qualified_for_decoding(){
    let plain=eml("UTF-8","7bit",b"prova");
    for extra in [b"Subject: =?cp850?Q?test?=\r\n".as_slice(), b"Content-Disposition: attachment; filename*=cp850''test\r\n", b" Content-Type: text/plain\r\n"]{
        let mut packet=extra.to_vec();
        packet.extend(&plain);
        assert!(scoped(&packet).is_err());
    }
    for item in [eml("utf-8","base64",b"dGVzdA=="), b"Content-Type: multipart/mixed; boundary=example\r\n\r\n".to_vec()]{
        assert!(scoped(&item).is_err());
    }
    assert!(scoped(&eml("utf-8","8bit",&vec![b'a';CAP])).is_err());
}

#[test]
fn the_unchanged_dos_message_demonstrates_why_the_gate_is_required(){
    let raw=eml("IBM850","8bit",b"c\x84");
    let want=match std::env::var("R33_ARM").expect("arm").as_str(){
        "baseline"=>"cä",
        "restricted"=>"c�",
        _=>panic!("arm"),
    };
    assert_eq!(parse(&raw,&Limits::default()).root.text(),want);
    assert_eq!(scoped(&raw),Err("charset"));
}
