//! Experimental Core contract for resuming a project with an interchangeable adapter.

#[derive(Debug, PartialEq, Eq)]
pub enum ResumeError {
    UnsupportedVersion,
    WrongProject,
    StaleRevision,
}

pub struct Snapshot<'a> {
    pub version: u32,
    pub revision: u64,
    pub project_id: &'a str,
    pub decision: &'a str,
    pub procedure_version: &'a str,
    pub next_step: &'a str,
}

pub fn resume<T>(
    snapshot: &Snapshot<'_>,
    expected_project: &str,
    expected_revision: u64,
    adapter: impl FnOnce(&Snapshot<'_>) -> T,
) -> Result<T, ResumeError> {
    if snapshot.version != 1 {
        return Err(ResumeError::UnsupportedVersion);
    }
    if snapshot.project_id != expected_project {
        return Err(ResumeError::WrongProject);
    }
    if snapshot.revision != expected_revision {
        return Err(ResumeError::StaleRevision);
    }
    Ok(adapter(snapshot))
}

#[cfg(test)]
mod tests {
    use super::*;

    fn fixture() -> Snapshot<'static> {
        Snapshot {
            version: 1,
            revision: 3,
            project_id: "synthetic-project",
            decision: "retain sources",
            procedure_version: "2",
            next_step: "review",
        }
    }

    #[test]
    fn both_adapters_receive_the_same_context() {
        let project = fixture();
        let google = resume(&project, project.project_id, 3, |state| {
            ("antigravity", state.decision.to_owned(), state.procedure_version.to_owned(), state.next_step.to_owned())
        }).unwrap();
        let codex = resume(&project, project.project_id, 3, |state| {
            ("codex", state.decision.to_owned(), state.procedure_version.to_owned(), state.next_step.to_owned())
        }).unwrap();
        assert_ne!(google.0, codex.0);
        assert_eq!((google.1, google.2, google.3), (codex.1, codex.2, codex.3));
    }

    #[test]
    fn rejects_wrong_project_before_adapter() {
        assert_eq!(
            resume(&fixture(), "another-project", 3, |_| -> () { panic!("adapter called") }),
            Err(ResumeError::WrongProject)
        );
    }

    #[test]
    fn rejects_unknown_version_before_adapter() {
        let project = Snapshot { version: 2, ..fixture() };
        assert_eq!(
            resume(&project, project.project_id, 3, |_| -> () { panic!("adapter called") }),
            Err(ResumeError::UnsupportedVersion)
        );
    }

    #[test]
    fn rejects_stale_revision_before_adapter() {
        let project = fixture();
        assert_eq!(
            resume(&project, project.project_id, 2, |_| -> () { panic!("adapter called") }),
            Err(ResumeError::StaleRevision)
        );
    }
}
