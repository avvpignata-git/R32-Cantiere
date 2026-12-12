#!/bin/bash
set -euo pipefail
[ "$#" -eq 1 ] || { echo "usage: bash $0 VERIFIED_CODEX_BINARY" >&2; exit 2; }
bin="$(realpath -e "$1")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
mkdir home run git
git -C git init -q
unshare -Urn env -i HOME="$tmp/home" CODEX_HOME="$tmp/home" PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash -eu -o pipefail -c '
bin="$1"
version="$("$bin" --version)"
[[ "$version" = "codex-cli 0.177.0-alpha.2.1" ]]
printf "%s\n" "$version"
cd git
check(){
  name="$1" clue="$2"; shift 2
  set +e
  timeout 6 "$bin" "$@" </dev/null > "../run/$name.out" 2> "../run/$name.err"
  status=$?
  set -e
  [ "$status" -gt 0 ] && [ "$status" -lt 124 ]
  grep -Fq -- "$clue" "../run/$name.err" "../run/$name.out"
  printf "%s\t%s\t%s\n" "$name" "$status" "$clue"
}
check not_signed_in "Not logged in" login status
check env_without_cloud "--env requires --cloud" exec --env r33-fixture-not-a-real-environment --json -
check empty_env "--env requires a saved environment ID" exec --cloud --env "" --json -
check unsupported_sandbox "cannot apply local provider, profile, permission, or worktree options" exec --cloud --sandbox read-only --json -
check unsupported_remote "cannot be combined with --remote" exec --cloud --remote unix:// --json -
check bad_resume "Cloud resume uses the thread" exec resume --cloud --env r33-fixture-not-a-real-environment -
set +e
timeout 6 "$bin" exec --cloud --env r33-fixture-not-a-real-environment --json - </dev/null > ../run/empty.out 2> ../run/empty.err
status=$?
set -e
[ "$status" -gt 0 ] && [ "$status" -lt 124 ]
[ ! -s ../run/empty.out ]
if grep -Fq "Cloud cannot enforce managed execution requirements" ../run/empty.err; then
  printf "empty_prompt\t%s\tmanaged execution requirements stop native cloud\n" "$status"
elif grep -Fq "No prompt provided via stdin." ../run/empty.err; then
  printf "empty_prompt\t%s\tstdin was empty\n" "$status"
else
  printf "Unexpected failure: redacted CLI output not presented as a verified result\n" >&2
  exit 1
fi
' _ "$bin"
