from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text()
guard=Path(sys.argv[2]).read_text()
target=Path(sys.argv[3])
path=target/'r33-fixtures'
path.mkdir(exist_ok=True)
line='    let media = headers.get("content-type").map(parse_params).unwrap_or_default();'
assert src.count(line)==1
(target/'r33_names.rs').write_text(src.replace(line,'    names_profile(&headers)?;\n'+line)+guard)
