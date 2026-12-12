#[path = "../../r33/harness-g0/core-rust/project_resume.rs"]
mod project_resume;

use durare::{DurableContext, DurableEngine, Error, Result, SqliteProvider, WorkflowOptions};
use std::sync::{Arc, atomic::{AtomicUsize, Ordering}};

#[derive(Debug, PartialEq, Eq, serde::Serialize, serde::Deserialize)]
struct SessionCheckpoint {
    project_id: String,
    revision: u32,
    source_reference: String,
    next_step: String,
}

impl SessionCheckpoint {
    fn for_project(project_id: String) -> Self {
        Self {
            source_reference: format!("{project_id}/source-01"),
            project_id,
            revision: 1,
            next_step: "review-sources".to_owned(),
        }
    }
}

fn register(engine: &mut DurableEngine, calls: Arc<AtomicUsize>) {
    engine.register("r33_synthetic_project", move |ctx: DurableContext, project: String| {
        let calls = Arc::clone(&calls);
        async move {
            ctx.step("prepare_source_review", || async move {
                calls.fetch_add(1, Ordering::SeqCst);
                Ok::<_, Error>(SessionCheckpoint::for_project(project))
            }).await
        }
    });
}

#[tokio::test]
async fn reopens_project_without_repeating_checkpoint() -> Result<()> {
    let path = std::env::temp_dir().join(format!("r33-{}.db", uuid::Uuid::new_v4()));
    let url = format!("sqlite://{}", path.display());
    let calls = Arc::new(AtomicUsize::new(0));
    let restart_dir = std::env::var_os("R33_RESTART_DIR");
    let replay = std::env::var_os("R33_REPLAY").is_some();
    let url = restart_dir.as_ref().map(|dir| format!("sqlite://{}", std::path::Path::new(dir).join("projects.db").display())).unwrap_or(url);
    for _ in 0..if restart_dir.is_some() { 1 } else { 2 } {
        let mut engine = DurableEngine::new(Arc::new(SqliteProvider::connect(&url).await?)).await?;
        register(&mut engine, Arc::clone(&calls));
        for project in ["synthetic-a", "synthetic-b"] {
            let result: SessionCheckpoint = engine.start(
                "r33_synthetic_project",
                project.to_owned(),
                WorkflowOptions::with_id(project),
            ).await?.result().await?;
            assert_eq!(result, SessionCheckpoint::for_project(project.to_owned()));
            let memory = [project_resume::MemoryRef {
                id: &result.source_reference,
                project_id: &result.project_id,
                approved: true,
            }];
            let snapshot = project_resume::Snapshot {
                version: 1,
                revision: u64::from(result.revision),
                project_id: &result.project_id,
                decision: "retain sources",
                procedure_version: "1",
                next_step: &result.next_step,
                memory: &memory,
            };
            project_resume::resume(&snapshot, project, 1, |context| {
                assert_eq!(context.project_id, project);
                assert_eq!(context.next_step, "review-sources");
                assert_eq!(context.memory_ids, vec![result.source_reference.as_str()]);
            }).expect("resume persisted project through the Core contract");
        }
    }
    assert_eq!(calls.load(Ordering::SeqCst), if replay { 0 } else { 2 });
    let _ = std::fs::remove_file(path);
    Ok(())
}
