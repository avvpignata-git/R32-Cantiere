// Included alongside the existing R33 Rust citation tests, in a temporary build only.
mod pst_inventory_probe;
mod read_embedded;

#[cfg(test)]
mod pst_scope_tests {
    use super::*;
    use std::{fs, io::Cursor};
    use work_selection::Draft;

    fn recover(path: &str) -> Vec<u8> {
        let cms = fs::read(path).unwrap();
        let data = pst_inventory_probe::archive(&cms);
        let mut reader = craft_pst::Pst::open(Cursor::new(data.as_slice())).unwrap();
        let id = pst_inventory_probe::find_ref(&mut reader);
        read_embedded::extract(&mut reader, &id, 0, 65_536).unwrap()
    }

    fn case(path: &str, project: &str, revision: &str, start: usize) -> Option<String> {
        let bytes = recover(path);
        let digest_text = fs::read_to_string("payload.sha256").unwrap();
        let digest = digest_text.split_ascii_whitespace().next().unwrap();
        let state = Selection {
            project, root: "root", active: "a", version: 0,
            procedure: "r1", decisions: &[],
        };
        let records = Catalog::from([
            ((project, "root"), Draft { project, parent: None }),
            ((project, "a"), Draft { project, parent: Some("root") }),
        ]);
        let links = Links::from([(("p", "a"), &["ref"][..])]);
        let anchors = Anchors::from([
            (("p", "ref"), LocalAnchor {
                project: "p", document: "f", revision: "v1", digest, start, end: 16,
            }),
        ]);
        let snapshots = Snapshots::from([(("p", "f"), LocalSnapshot {
            project: "p", document: "f", revision, kind: "utf8-file", bytes: &bytes,
        })]);
        read_citation(&state, &records, &links, &anchors, &snapshots, "ref", tests::gnu_sha256)
            .map(str::to_owned)
    }

    #[test]
    fn original_payload_matches_and_changed_surroundings_do_not_reuse_reference() {
        let original = recover("scope-original.cms");
        let changed = recover("scope-changed.cms");
        assert_ne!(original, changed);
        assert_eq!(&original[5..16], &changed[5..16]);
        assert_eq!(case("scope-original.cms", "p", "v1", 5).as_deref(), Some("È la fonte"));
        assert_eq!(case("scope-changed.cms", "p", "v1", 5), None);
    }

    #[test]
    fn old_revision_and_other_project_are_refused_on_same_bytes() {
        assert_eq!(case("scope-original.cms", "p", "v2", 5), None);
        assert_eq!(case("scope-original.cms", "q", "v1", 5), None);
    }

    #[test]
    fn half_of_utf8_character_is_not_a_passage() {
        assert_eq!(case("scope-original.cms", "p", "v1", 6), None);
    }
}
