// Strict specimen profile for the two MIME fields from which craft-mime derives filenames.
fn approved_name(value: &str, base: &str) -> Result<Option<String>, Rejected> {
    let bad=Rejected::Unsupported;
    if !value.is_ascii() || value.bytes().any(|b| b.is_ascii_control()&&b!=b'\t') { return Err(bad) }
    // Quoted semicolons are literal. Escaped quotes are not in this tested profile.
    if value.contains('\\') {return Err(bad)}
    let mut quoted=false;
    let mut start=0;
    let mut pieces=Vec::new();
    for (i,c) in value.char_indices(){
        match c{
            '"' => quoted=!quoted,
            ';' if !quoted=>{pieces.push(&value[start..i]);start=i+1;}
            _=>{},
        }
    }
    if quoted{return Err(bad)}
    pieces.push(&value[start..]);
    let mut seen=std::collections::BTreeSet::new();
    let mut result=None;
    for param in &pieces[1..]{
        let (key,raw)=param.split_once('=').ok_or(Rejected::Unsupported)?;
        let key=key.trim().to_ascii_lowercase();
        let raw=raw.trim();
        if key.is_empty() || !key.bytes().all(|b| b.is_ascii_alphanumeric() || matches!(b,b'-'|b'*'|b'_')) || !seen.insert(key.clone()) {return Err(Rejected::Unsupported)}
        if key.strip_prefix(base).is_some_and(|tail| tail.starts_with('*')&&tail!="*"){return Err(Rejected::Unsupported)}
        let extended=key.strip_suffix("*")==Some(base);
        if key!=base&&!extended {continue}
        if result.is_some(){return Err(Rejected::Unsupported)}
        let name=if extended{
            let mut fields=raw.splitn(3,'\'');
            let charset=fields.next().unwrap_or("");
            let lang=fields.next().ok_or(Rejected::Unsupported)?;
            let wire=fields.next().ok_or(Rejected::Unsupported)?;
            if !charset.eq_ignore_ascii_case("utf-8") || !lang.bytes().all(|b|b.is_ascii_alphanumeric()||b==b'-'){return Err(Rejected::Unsupported)}
            let mut bytes=Vec::new();
            let mut input=wire.bytes();
            while let Some(b)=input.next(){
                if b==b'%' {
                    let a=input.next().and_then(|b|(b as char).to_digit(16)).ok_or(Rejected::Unsupported)?;
                    let b=input.next().and_then(|b|(b as char).to_digit(16)).ok_or(Rejected::Unsupported)?;
                    bytes.push(((a<<4)|b) as u8);
                } else if b.is_ascii_alphanumeric()||b"!#$&+-.^_`|~".contains(&b){bytes.push(b)}
                else{return Err(Rejected::Unsupported)}
            }
            String::from_utf8(bytes).map_err(|_|Rejected::Unsupported)?
        }else if let Some(inner)=raw.strip_prefix('"').and_then(|x|x.strip_suffix('"')){
            if inner.contains('"')||inner.contains("=?"){return Err(Rejected::Unsupported)}
            inner.to_owned()
        }else{
            if !raw.bytes().all(|b|b.is_ascii_alphanumeric()||b"!#$%&'+-.^_`|~".contains(&b)){return Err(Rejected::Unsupported)}
            raw.to_owned()
        };
        if name.is_empty()||name.chars().any(char::is_control) {return Err(Rejected::Unsupported)}
        result=Some(name);
    }
    // Check independent decoding against the actual parser's interpretation.
    if parse_params(value).text(base)!=result {return Err(Rejected::Unsupported)}
    Ok(result)
}
fn names_profile(headers:&craft_mime::Headers)->Result<(),Rejected>{
    let d=headers.get("content-disposition").map(|v|approved_name(v,"filename")).transpose()?.flatten();
    let t=headers.get("content-type").map(|v|approved_name(v,"name")).transpose()?.flatten();
    if d.is_some()&&t.is_some(){return Err(Rejected::Unsupported)}
    Ok(())
}

#[test]
fn name_literals_match_independent_oracle_and_never_serve_as_paths(){
    for spec in [
        ("ascii","filename=\"a;b.pdf\""),
        ("utf8","filename*=utf-8''Perizia-citt%C3%A0.pdf"),
    ]{
        let raw=fixture(&format!("extra-{}.eml",spec.0));
        assert!(std::str::from_utf8(&raw).unwrap().contains(spec.1));
        let out=manifest(&raw,&capped()).unwrap();
        assert_eq!(out.len(),2);
        let reference=fixture(&format!("extra-{}.oracle.tsv",spec.0));
        let full=parse(&raw,&capped());
        let parts=full.root.leaves();
        let rows=out.iter().zip(parts).map(|(r,p)|format!("{}\t{}\t{}\n",r.ordinal,hex(r.declared_name.as_deref().unwrap().as_bytes()),hex(p.data()))).collect::<String>();
        assert_eq!(rows.as_bytes(),reference);
    }
}

#[test]
fn unsupported_or_ambiguous_second_attachment_does_not_emit_the_first(){
    for name in ["dos","ew","both","cross","continued","badhex","invalid-utf8","duplicate"]{
        let raw=fixture(&format!("extra-{name}.eml"));
        let full=parse(&raw,&capped());
        assert_eq!(full.root.leaves().len(),2);
        assert_eq!(full.root.leaves()[0].file_name().as_deref(),Some("prima.txt"));
        assert_eq!(manifest(&raw,&capped()),Err(Rejected::Unsupported),"{name}");
    }
}

#[test]
fn dos_name_changes_without_the_gate_but_the_attachment_bytes_do_not(){
    let raw=fixture("extra-dos.eml");
    let full=parse(&raw,&capped());
    let name=match std::env::var("R33_ARM").expect("arm").as_str(){
        "baseline"=>"Perizia-cittä.pdf",
        "restricted"=>"Perizia-citt�.pdf",
        _=>panic!("arm"),
    };
    let leaves=full.root.leaves();
    assert_eq!(leaves[1].file_name().as_deref(),Some(name));
    assert_eq!(leaves[1].data(),b"ABC");
}
