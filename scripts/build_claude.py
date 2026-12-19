"""Build the Claude web skill ZIP with host-specific setup advice."""
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import release

ORIGINAL = (
    "For model/setup advice recommend the latest available host Instant at normal/default settings; "
    "you cannot select model/effort and high reasoning is unnecessary."
)
CLAUDE = (
    "For routine proofreading, recommend the latest available Instant at normal settings in ChatGPT only. "
    "In Claude and other hosts, start with the default model and effort. "
    "Do not guess an Instant equivalent or claim a tested model preference. "
    "You cannot select model/effort. High reasoning is unnecessary."
)


def build() -> Path:
    snapshot = dict(release._snapshot_runtime())
    skill = snapshot[release.EXPECTED_SKILL].decode("utf-8")
    if skill.count(ORIGINAL) != 1:
        raise ValueError("Review Claude setup advice after the shared model guidance changed")
    snapshot[release.EXPECTED_SKILL] = skill.replace(ORIGINAL, CLAUDE).encode("utf-8")
    release.validate(snapshot)
    files = {name.removeprefix("skills/"): data for name, data in snapshot.items()
             if name.startswith("skills/proofreader-pro/")}
    output = release.ROOT / "dist" / "proofreader-pro.zip"
    if output.parent.is_symlink():
        raise ValueError("dist must be a regular directory")
    output.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as directory:
        archive = Path(directory) / output.name
        release._write_archive(archive, files)
        release._verify_archive(archive, files)
        archive.replace(output)
    return output


if __name__ == "__main__":
    print(build())
