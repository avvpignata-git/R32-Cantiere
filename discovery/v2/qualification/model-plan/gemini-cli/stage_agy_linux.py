"""Stage the pinned public Linux x86_64 CLI without installing or running it."""
import argparse
import hashlib
from pathlib import Path
import platform
import shutil
import stat
import tarfile
import tempfile
import urllib.request

URL = ("https://storage.googleapis.com/antigravity-public/antigravity-cli/"
       "1.5.27-6126849739325440/linux-x64/cli_linux_x64.tar.gz")
ARCHIVE_SIZE = 110165050
ARCHIVE_SHA512 = ("10e4b681c388e020d56f25e07c1838d5dee2a23a57b2cd36bc354c02a58d212b6cbc"
                  "3b0b7e713c8acd697ac1e74317abbd60aeebb6351ae21c3a158c7ecef8be")
BINARY_SIZE = 323187688
BINARY_SHA256 = "fc82b2d1a2bd7e70eca6aca6e77094cc05026be44ded2de33019f5cb5749ae10"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def copy_hashed(inp, out, length, algorithm, expected):
    digest = hashlib.new(algorithm)
    total = 0
    while part := inp.read(1 << 20):
        total += len(part)
        if total > length:
            raise ValueError("Artifact exceeds pinned length")
        digest.update(part)
        out.write(part)
    if total != length or digest.hexdigest() != expected:
        raise ValueError("Artifact does not match pinned length and digest")


def stage(parent, archive=None):
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise ValueError("This pin is only Linux x86_64")
    root = Path(tempfile.mkdtemp(prefix="r33-agy-", dir=parent))
    try:
        # Keep a checked private copy, so the input cannot change between verify and extract.
        cached = root / "release"
        opener = urllib.request.build_opener(NoRedirect())
        source = archive.open("rb") if archive else opener.open(URL, timeout=30)
        with source as inp, cached.open("xb") as out:
            copy_hashed(inp, out, ARCHIVE_SIZE, "sha512", ARCHIVE_SHA512)
        with tarfile.open(cached, "r:gz") as tar:
            info = tar.next()
            if info is None or info.name != "antigravity" or not info.isfile() or info.size != BINARY_SIZE:
                raise ValueError("Unexpected release member")
            binary = root / "agy"
            with tar.extractfile(info) as inp, binary.open("xb") as out:
                copy_hashed(inp, out, BINARY_SIZE, "sha256", BINARY_SHA256)
            if tar.next() is not None:
                raise ValueError("Unexpected extra release members")
        cached.unlink()
        binary.chmod(stat.S_IRUSR | stat.S_IXUSR)
        return binary
    except BaseException:
        shutil.rmtree(root)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--parent", type=Path, required=True, help="existing trusted output directory")
    p.add_argument("--archive", type=Path, help="use a previously downloaded archive instead of HTTPS")
    a = p.parse_args()
    print(stage(a.parent.resolve(strict=True), a.archive))


if __name__ == "__main__":
    main()
