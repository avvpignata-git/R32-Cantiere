// R33 lab adapter: no file path, no writes, and no assertion about signatures.
use craft_pst::{AttachmentContent, Cap, Error, MessageRef, Pst};
use std::io::{Read, Seek};

const LAB_MAX: u64 = 65_536;

#[derive(Debug, PartialEq, Eq)]
pub enum Stop {
    NoAttachment, NotInline, TooLarge, ReadError, NoEmbeddedContent,
}

pub fn extract<R: Read + Seek>(
    pst: &mut Pst<R>, message: &MessageRef, index: usize, limit: u64,
) -> Result<Vec<u8>, Stop> {
    let details = pst.message(message).map_err(|_| Stop::ReadError)?;
    let attachment = details.attachments.get(index).ok_or(Stop::NoAttachment)?;
    let AttachmentContent::Data { size } = attachment.content else { return Err(Stop::NotInline) };
    let limit = limit.min(LAB_MAX);
    if size > limit { return Err(Stop::TooLarge); }
    let body = pst.attachment_reader(&attachment.id).map_err(|e| match e {
        Error::Cap(Cap::AttachmentSize) => Stop::TooLarge,
        _ => Stop::ReadError,
    })?;
    let mut raw = Vec::new();
    body.take(limit + 1).read_to_end(&mut raw).map_err(|_| Stop::ReadError)?;
    if raw.len() as u64 > limit { return Err(Stop::TooLarge); }
    if raw.len() as u64 != size { return Err(Stop::ReadError); }
    craft_ber::signed_content(&raw).ok_or(Stop::NoEmbeddedContent)
}
