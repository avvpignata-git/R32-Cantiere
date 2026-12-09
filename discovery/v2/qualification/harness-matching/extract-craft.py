"""Generate a test-only source file using an unchanged function from pinned Craft source."""
from pathlib import Path
src = Path("js_compare.upstream.rs").read_text()
start = src.index("fn claim_pass<")
end = src.index("\n#[derive(Clone, Copy)]", start)
Path("craft-test.rs").write_text(
    "use std::collections::{BTreeSet, HashMap, VecDeque};\nuse std::hash::Hash;\n"
    + src[start:end] + "\n" + Path("craft-cases.rs").read_text()
)
