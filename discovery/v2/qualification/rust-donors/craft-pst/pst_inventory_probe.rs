use std::io::{Cursor, Read};

use craft_pst::{
    AttachmentContent, Cap, Encryption, Error, Format, Limits, MessageRef, Pst,
    test_writer::{AttachSpec, FileSpec, FolderSpec, Layout, MessageSpec, build},
};

pub fn archive(payload: &[u8]) -> Vec<u8> { archive_optional(Some(payload)) }

pub fn archive_optional(payload: Option<&[u8]>) -> Vec<u8> {
    build(&FileSpec {
        layout: Layout::new(Format::Unicode, Encryption::None),
        password: None, password_ansi: false, name: "R33 archivio fittizio".into(),
        folders: vec![FolderSpec {
            name: "Posta di prova".into(), class: Some("IPF.Note".into()),
            messages: vec![MessageSpec {
                class: "IPM.Note".into(),
                subject: "Ricevuta sintetica: città".into(),
                attachments: payload.into_iter().map(|bytes| AttachSpec::File {
                    name: "allegato.r33".into(), mime: "application/octet-stream".into(),
                    data: bytes.to_vec(),
                }).collect(),
                ..Default::default()
            }],
            children: Vec::new(),
        }],
        named: Vec::new(), named_strings: Vec::new(),
    })
}

pub fn find_ref(reader: &mut Pst<Cursor<&[u8]>>) -> MessageRef {
    let walk = reader.walk_folders().unwrap();
    let folder = walk.folders.iter().find(|f| f.folder.name == "Posta di prova").unwrap();
    let items = reader.items(folder.folder.id).unwrap();
    assert_eq!(items.items.len(), 1);
    assert_eq!(items.items[0].properties.text(0x0037).as_deref(), Some("Ricevuta sintetica: città"));
    MessageRef::item(items.items[0].id)
}

pub fn metadata(reader: &mut Pst<Cursor<&[u8]>>) -> craft_pst::Message {
    let id = find_ref(reader);
    let message = reader.message(&id).unwrap();
    assert_eq!(message.attachments.len(), 1);
    assert_eq!(message.attachments[0].file_name.as_deref(), Some("allegato.r33"));
    message
}

const CONTENT: &[u8] = b"R33 synthetic data\r\n\x00\xff";

#[test]
fn lists_folder_message_and_attachment_and_recovers_exact_bytes() {
    let bytes = archive(CONTENT);
    let mut reader = Pst::open(Cursor::new(bytes.as_slice())).unwrap();
    let message = metadata(&mut reader);
    assert_eq!(message.attachments[0].content, AttachmentContent::Data { size: CONTENT.len() as _ });
    let mut result = Vec::new();
    reader.attachment_reader(&message.attachments[0].id).unwrap().read_to_end(&mut result).unwrap();
    assert_eq!(result, CONTENT);
}

#[test]
fn small_attachment_cap_keeps_metadata_but_refuses_body() {
    let bytes = archive(CONTENT);
    let mut reader = Pst::open_with(Cursor::new(bytes.as_slice()), Limits {
        max_attachment_bytes: CONTENT.len() as u64 - 1, ..Default::default()
    }).unwrap();
    let message = metadata(&mut reader);
    assert_eq!(reader.attachment_reader(&message.attachments[0].id).err(),
               Some(Error::Cap(Cap::AttachmentSize)));
}

#[test]
fn too_short_fixture_does_not_open_as_an_archive() {
    let bytes = archive(CONTENT);
    assert!(Pst::open(Cursor::new(&bytes[..32])).is_err());
}
