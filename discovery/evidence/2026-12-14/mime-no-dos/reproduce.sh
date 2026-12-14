#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$1
craft=$2
cargo=$3
rustc=$4
work=$5
original=discovery/v2/qualification/mime-intake/differential
pin=9ad8eeec689bf40674bef0ce29fd193f516fb4e9
mkdir -p "$work"
work=$(cd "$work" && pwd)
for f in Cargo.lock workspace.toml strict.rs fixtures.py; do
  git -C "$repo" show "$pin:$original/$f" > "$work/$f"
done
if [ ! -d "$work/vendor" ]; then
  python3 "$here/vendor.py" "$work/Cargo.lock" "$work/vendor" >"$work/vendor.log"
fi
for arm in baseline restricted; do
  mkdir "$work/$arm"
  if [ "$arm" = restricted ]; then
    git -C "$craft" archive 32764922248316a8888aa68721cda80c368d505b crates/mime | tar -xf - -C "$work/$arm"
  else
    git -C "$craft" archive 32764922248316a8888aa68721cda80c368d505b crates/mime crates/codepage | tar -xf - -C "$work/$arm"
  fi
  cp "$work/workspace.toml" "$work/$arm/Cargo.toml"
  cp "$work/Cargo.lock" "$work/$arm/Cargo.lock"
  python3 "$here/prepare.py" "$work/$arm" "$arm"
  cp "$here/profile.rs" "$work/$arm/crates/mime/tests/r33_profile.rs"
  fixtures="$work/$arm/crates/mime/tests/r33-fixtures"
  python3 "$work/fixtures.py" "$fixtures"
  python3 "$here/name-fixtures.py" "$fixtures"
  python3 "$here/prepare-names.py" "$work/strict.rs" "$here/name-guard.rs" "$work/$arm/crates/mime/tests"
  (
    cd "$work/$arm"
    isolated(){
      unshare -Urn env -i PATH="$(dirname "$rustc"):/usr/bin:/bin" LC_ALL=C.UTF-8 R33_ARM="$arm" RUSTC="$rustc" CARGO_HOME="$work/cargo-home" CARGO_TARGET_DIR="$work/$arm-target" "$cargo" \
      --config 'source.crates-io.replace-with="verified-local"' --config "source.verified-local.directory=\"$work/vendor\"" "$@"
    }
    isolated tree -p craft-mime --locked --offline >"$work/$arm.tree"
    isolated test -p craft-mime --test r33_profile --locked --offline >"$work/$arm.log" 2>&1
    grep 'test result' "$work/$arm.log"
    isolated test -p craft-mime --test r33_names --locked --offline >"$work/$arm-names.log" 2>&1
    grep 'test result' "$work/$arm-names.log"
  )
done
grep -q craft-codepage "$work/baseline.tree"
! grep -q craft-codepage "$work/restricted.tree"
