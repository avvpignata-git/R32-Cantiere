use craft_mime::{parse,Limits};

#[derive(Debug,PartialEq,Eq)]
struct Attachment {
    ordinal:usize,
    // These are sender-declared display fields. There is deliberately no filesystem path.
    declared_name:Option<String>,
    declared_media_type:Option<String>,
    decoded_size:usize,
}
#[derive(Debug,PartialEq,Eq)]
enum Admission { Truncated, AttachmentManifest(Vec<Attachment>) }

fn manifest(bytes:&[u8],limits:&Limits) -> Admission {
    let msg=parse(bytes,limits);
    if msg.truncated { return Admission::Truncated; }
    let entries=msg.root.leaves().into_iter()
        .filter_map(|leaf|{
            let declared_name=leaf.file_name();
            if leaf.disposition().value!="attachment" && declared_name.is_none(){return None;}
            Some((leaf,declared_name))
        })
        .enumerate()
        .map(|(i,(leaf,declared_name))|Attachment{
            ordinal:i+1,declared_name,declared_media_type:leaf.declared_media_type().map(str::to_owned),
            decoded_size:leaf.data().len()
        }).collect();
    Admission::AttachmentManifest(entries)
}
#[test]
fn duplicates_remain_distinct_and_any_limit_rejects_the_manifest() {
    let eml=concat!(
        "From: synthetic@example.invalid\r\nContent-Type: multipart/mixed; boundary=fixture\r\n\r\n",
        "--fixture\r\nContent-Type: text/plain\r\n\r\nBody-not-attachment\r\n",
        "--fixture\r\nContent-Type: application/octet-stream\r\n",
        "Content-Disposition: attachment; filename=proof.bin\r\nContent-Transfer-Encoding: base64\r\n\r\nAAEC/w==\r\n",
        "--fixture\r\nContent-Type: text/plain\r\n",
        "Content-Disposition: attachment; filename=proof.bin\r\n\r\nabc\r\n",
        "--fixture--\r\n",
    ).as_bytes();
    let limits=Limits{max_input:4096,max_parts:8,max_depth:4,max_decoded:1024,..Limits::default()};
    assert_eq!(manifest(eml,&limits),Admission::AttachmentManifest(vec![
        Attachment{ordinal:1,declared_name:Some("proof.bin".into()),declared_media_type:Some("application/octet-stream".into()),decoded_size:4},
        Attachment{ordinal:2,declared_name:Some("proof.bin".into()),declared_media_type:Some("text/plain".into()),decoded_size:3},
    ]));
    for gate in [
        Limits{max_input:40,..limits}, Limits{max_parts:2,..limits},
        Limits{max_decoded:2,..limits}, Limits{max_depth:0,..limits},
    ]{
        assert_eq!(manifest(eml,&gate),Admission::Truncated);
    }
}
