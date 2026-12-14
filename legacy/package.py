"""Build a reproducible, allowlisted offline teaching ZIP using Python 3."""

import argparse
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "legacy/index.html",
    "legacy/dhaka.jpg",
    "legacy/Pass-it-on.pdf",
    "legacy/Pass-it-on.html",
    "youth-lab/RM-Lab.html",
    "youth-lab/RM-Lab.pdf",
    "open-math/Open-Math.html",
    "open-math/Math-Book.pdf",
    "open-math/LICENSE",
    "open-math/README.md",
    "Portfolio.html",
    "projects/review-scope.md",
    "chatty-nexus-open/publications/005-nexus-bangla-rural-learning.md",
)

START = """RM · শুরু করুন / Quick start

১. পুরো ZIP ফাইলটি খুলে সব ফাইল একসঙ্গে বের করুন। ফোল্ডারের নাম বদলাবেন না।
২. ব্রাউজারে legacy/index.html খুলুন। অনুশীলনের জন্য ইন্টারনেট লাগে না।
৩. বই বদলের মেলার জন্য legacy/Pass-it-on.pdf ছাপান। বাংলা ১ম পাতা, ইংরেজি ২য়।
৪. আরও অনুশীলন পাবেন youth-lab/RM-Lab.pdf ও open-math/Math-Book.pdf ফাইলে।
বাইরের ওয়েবসাইটের লিংক খুলতে ইন্টারনেট লাগবে। .md ফাইল টেক্সট এডিটরে পড়তে পারবেন।

1. Extract the entire ZIP and keep the folders together.
2. Open legacy/index.html in a browser. The activities work offline.
3. Print legacy/Pass-it-on.pdf for the swap. Page 1 is Bangla and page 2 English.
4. For more practice, print youth-lab/RM-Lab.pdf or open-math/Math-Book.pdf.
External websites need internet access. Read .md files in a text editor.

Optional file check from the extracted folder on Linux
sha256sum -c SHA256SUMS
"""


def build(output):
    if output.suffix.lower() != ".zip" or output.is_symlink():
        raise ValueError("Choose a .zip output path that is not a symlink")
    entries = {"START-HERE.txt": START.encode("utf-8")}
    for name in FILES:
        path = ROOT / name
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError(f"Expected a regular file without symlinks: {name}")
        entries[name] = path.read_bytes()
    entries["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in entries.items()
    ).encode("ascii")

    with TemporaryDirectory(dir=output.parent) as temp:
        archive = Path(temp) / "release.zip"
        with ZipFile(archive, "w") as bundle:
            for name, data in entries.items():
                info = ZipInfo(name)  # Fixed 1980 timestamp, independent of file mtimes.
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                bundle.writestr(info, data, compress_type=ZIP_DEFLATED)
        archive.replace(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    try:
        build(parser.parse_args().output)
    except (OSError, ValueError) as error:
        parser.error(str(error))
