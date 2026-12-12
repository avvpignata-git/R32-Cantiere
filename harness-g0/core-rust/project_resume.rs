//! Experimental Core contract for resuming a project with an interchangeable adapter.

#[derive(Debug, PartialEq, Eq)]
pub enum ResumeError {
    UnsupportedVersion,
    WrongProject,
    StaleRevision,
    DuplicateMemoryReference,
}

pub struct MemoryRef<'a> {
    pub id: &'a str,
    pub project_id: &'a str,
    pub approved: bool,
}

pub struct Snapshot<'a> {
    pub version: u32,
    pub revision: u64,
    pub project_id: &'a str,
    pub decision: &'a str,
    pub procedure_version: &'a str,
    pub next_step: &'a str,
    pub memory: &'a [MemoryRef<'a>],
}

pub struct AdapterContext<'a> {
    pub project_id: &'a str,
    pub revision: u64,
    pub decision: &'a str,
    pub procedure_version: &'a str,
    pub next_step: &'a str,
    pub memory_ids: Vec<&'a str>,
}

pub fn resume<T>(
    snapshot: &Snapshot<'_>,
    expected_project: &str,
    expected_revision: u64,
    adapter: impl FnOnce(AdapterContext<'_>) -> T,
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
    let mut memory_ids: Vec<_> = snapshot.memory.iter()
        .filter(|entry| entry.approved && entry.project_id == expected_project)
        .map(|entry| entry.id)
        .collect();
    memory_ids.sort_unstable();
    if memory_ids.windows(2).any(|pair| pair[0] == pair[1]) {
        return Err(ResumeError::DuplicateMemoryReference);
    }

    Ok(adapter(AdapterContext {
        project_id: snapshot.project_id,
        revision: snapshot.revision,
        decision: snapshot.decision,
        procedure_version: snapshot.procedure_version,
        next_step: snapshot.next_step,
        memory_ids,
    }))
}

/// A consistent read of the current revision and its candidate snapshot.
pub struct StoredProject<'a> {
    pub current_revision: u64,
    pub snapshot: Snapshot<'a>,
}

pub trait ProjectStore {
    type Error;

    fn load(&self, project_id: &str) -> Result<StoredProject<'_>, Self::Error>;
}

#[derive(Debug, PartialEq, Eq)]
pub enum StoredResumeError<E> {
    Load(E),
    Validation(ResumeError),
}

pub fn resume_from_store<T, S: ProjectStore>(
    store: &S,
    project_id: &str,
    adapter: impl FnOnce(AdapterContext<'_>) -> T,
) -> Result<T, StoredResumeError<S::Error>> {
    let stored = store.load(project_id).map_err(StoredResumeError::Load)?;
    resume(&stored.snapshot, project_id, stored.current_revision, adapter)
        .map_err(StoredResumeError::Validation)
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
            memory: &[],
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

    struct FixtureStore {
        revision: u64,
    }

    impl ProjectStore for FixtureStore {
        type Error = &'static str;

        fn load(&self, project_id: &str) -> Result<StoredProject<'_>, Self::Error> {
            if project_id != "synthetic-project" {
                return Err("missing project");
            }
            Ok(StoredProject { current_revision: self.revision, snapshot: fixture() })
        }
    }

    #[test]
    fn uses_store_revision_and_propagates_missing_project() {
        let current = FixtureStore { revision: 3 };
        assert_eq!(
            resume_from_store(&current, "synthetic-project", |snapshot| snapshot.revision),
            Ok(3)
        );
        assert_eq!(
            resume_from_store(&current, "missing", |_| -> () { panic!("adapter called") }),
            Err(StoredResumeError::Load("missing project"))
        );
        let newer = FixtureStore { revision: 4 };
        assert_eq!(
            resume_from_store(&newer, "synthetic-project", |_| -> () { panic!("adapter called") }),
            Err(StoredResumeError::Validation(ResumeError::StaleRevision))
        );
    }

    #[test]
    fn projects_only_approved_memory_for_the_same_project() {
        let memory = [
            MemoryRef { id: "z", project_id: "synthetic-project", approved: true },
            MemoryRef { id: "foreign", project_id: "other", approved: true },
            MemoryRef { id: "unapproved", project_id: "synthetic-project", approved: false },
            MemoryRef { id: "a", project_id: "synthetic-project", approved: true },
        ];
        let project = Snapshot { memory: &memory, ..fixture() };
        let observed = resume(&project, project.project_id, project.revision, |context| {
            context.memory_ids.into_iter().map(str::to_owned).collect::<Vec<_>>()
        }).unwrap();
        assert_eq!(observed, ["a", "z"]);
    }

    #[test]
    fn refuses_duplicate_selected_memory_before_adapter() {
        let memory = ["synthetic-project"; 2].map(|project_id| MemoryRef {
            id: "duplicate", project_id, approved: true,
        });
        let project = Snapshot { memory: &memory, ..fixture() };
        assert_eq!(
            resume(&project, project.project_id, project.revision, |_| -> () { panic!("adapter called") }),
            Err(ResumeError::DuplicateMemoryReference)
        );
    }

    #[test]
    fn propagates_store_io_error_before_calling_adapter() {
        struct DiskStore(std::path::PathBuf);

        impl ProjectStore for DiskStore {
            type Error = std::io::Error;

            fn load(&self, _: &str) -> Result<StoredProject<'_>, Self::Error> {
                let text = std::fs::read_to_string(&self.0)?;
                let revision = text.trim().parse().map_err(|error| {
                    std::io::Error::new(std::io::ErrorKind::InvalidData, error)
                })?;
                Ok(StoredProject { current_revision: revision, snapshot: fixture() })
            }
        }

        // A regular file cannot act as the parent of a project record.
        let executable = std::env::current_exe().unwrap();
        let store = DiskStore(executable.join("revision"));
        match resume_from_store(&store, "synthetic-project", |_| -> () {
            panic!("adapter called after storage failure")
        }) {
            Err(StoredResumeError::Load(error)) => {
                assert_eq!(error.kind(), std::io::ErrorKind::NotADirectory);
            }
            other => panic!("expected filesystem error, got {other:?}"),
        }
    }
}
