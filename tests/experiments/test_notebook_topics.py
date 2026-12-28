"""Exercise the topic helper with real Git worktree discovery and allocation."""

from pathlib import Path
import subprocess


HELPER = (
    Path(__file__).resolve().parents[2]
    / "scripts/new-topic.sh"
)


def run(path, *command):
    return subprocess.run(command, cwd=path, capture_output=True, text=True)


def test_submission_topics_are_candidate_specific_and_worktree_safe(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    assert run(repo, "git", "init", "-q").returncode == 0
    (repo / "nb").mkdir()
    (repo / "nb/README.md").write_text("# Notebook index\n")
    assert run(repo, "git", "add", "nb/README.md").returncode == 0
    assert run(
        repo, "git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "-qm", "Initialize test repository",
    ).returncode == 0
    other = tmp_path / "other"
    assert run(repo, "git", "worktree", "add", "--detach", str(other)).returncode == 0

    def allocate(root, category, slug, issue="15"):
        result = run(root, "bash", str(HELPER), issue, category, slug)
        assert result.returncode == 0, result.stderr
        return result.stdout.strip()

    experiment = allocate(repo, "experiment", "decoder_replay")
    control = allocate(repo, "submission", "decoder_control")
    candidate = allocate(repo, "submission", "centering_off")
    assert control == "nb/submission/001-decoder_control"
    assert candidate == "nb/submission/002-centering_off"
    assert allocate(repo, "submission", "centering_off") == candidate
    assert allocate(repo, "experiment", "different_slug") == experiment
    assert (repo / candidate / "README.md").read_text().count("GitHub issue #15") == 1

    conflict = run(other, "bash", str(HELPER), "15", "submission", "centering_off")
    assert conflict.returncode != 0 and candidate in conflict.stderr
    conflict = run(repo, "bash", str(HELPER), "16", "submission", "centering_off")
    assert conflict.returncode != 0 and "already used" in conflict.stderr
    assert allocate(other, "submission", "centering_off_argmax") == "nb/submission/003-centering_off_argmax"
