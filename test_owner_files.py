"""Guard a configured file through the check, commit-message hook and queue.

Each history has a local bare default branch. The signing keys exist only in
that fixture. Run this module directly or select individual row numbers.
"""
import contextlib
import io
import json
import os
import shlex
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shoalmark as fm
from test_ask_ids import ENV, REL, mutated

OWNER = ("Owner", "one@example.invalid")
PRINCIPAL = ("Owner", "two@example.invalid")
SEAT = ("Seat", "seat@example.invalid")
FILE = "org/bot-brain.toml"
SIGNERS = REL + "/allowed_signers"
INTENT = REL + "/TRIAGE.md"


def environment(author, committer):
    return dict(ENV, GIT_AUTHOR_NAME=author[0], GIT_AUTHOR_EMAIL=author[1],
                GIT_COMMITTER_NAME=committer[0], GIT_COMMITTER_EMAIL=committer[1])


class Repo:
    def __init__(self, area, paths, signed=True, elsewhere=False):
        self.area, self.root, self.origin = area, area / "wc", area / "origin.git"
        self.root.mkdir(parents=True)
        self.git("init", "-q", "--initial-branch=main")
        self.git("init", "-q", "--bare", "--initial-branch=main", str(self.origin))
        self.git("remote", "add", "origin", str(self.origin))
        for name in ("owner", "seat", "other"):
            subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", name, "-f", str(area / name)],
                           check=True, capture_output=True)
        self.git("config", "gpg.format", "ssh")
        self.git("config", "gpg.ssh.allowedSignersFile", SIGNERS)
        self.config = ('name = "guard"\nowner = ' + json.dumps([w[1] + (" signed" if signed else "") for w in (OWNER, PRINCIPAL)])
                       + '\n[kinds]\nFM = "Work"\n[seats]\nreader = "' + SEAT[1] + ' signed"\n[rights]\nreader = ["answer"]\n')
        if elsewhere:
            self.config = 'tracker_dir = "unused"\n' + self.config + '[trackers]\nelsewhere = "another repo"\n'
        self.listed(paths)
        self.write(SIGNERS, self.signer(PRINCIPAL, "owner") + self.signer(SEAT, "seat"))
        self.write(INTENT, "# Triage\n\n## The intent\n\nAn ordinary fixture.\n")
        self.write(".gitignore", f"{REL}/index.html\n{REL}/view/\n")
        self.write(FILE, "size = 1\n")
        if paths and "sub/kept.toml" in paths:
            self.write("sub/shoalmark.toml", 'name = "sub"\n[kinds]\nFM = "Work"\n')
            self.write("sub/" + INTENT, "# Triage\n")
            self.write("sub/kept.toml", "size = 1\n")
        self.commit("First state", OWNER, "owner")
        self.land()
        code, _, err = self.cli(("--print-written",))
        if code:
            raise AssertionError(err.decode())
        if not elsewhere:
            self.commit("Record the index", OWNER, "owner")
            self.land()
        self.git("switch", "-q", "-c", "work")

    def git(self, *args, cwd=None, author=OWNER, committer=None):
        result = subprocess.run(["git", "-c", "commit.gpgsign=false", *args], cwd=cwd or self.root,
                                env=environment(author, committer or author), capture_output=True)
        if result.returncode:
            raise AssertionError(f"git {args[0]}: {result.stderr.decode()}")
        return result.stdout.decode().strip()

    def land(self):
        self.git("fetch", "-q", str(self.root), "refs/heads/main:refs/heads/main", cwd=self.origin)
        self.git("fetch", "-q", "origin")
        self.git("remote", "set-head", "origin", "main")

    def listed(self, paths):
        key = "" if paths is None else "owner_files = " + json.dumps(paths, ensure_ascii=False) + "\n"
        self.write("shoalmark.toml", key + self.config)

    def signer(self, who, key):
        return who[1] + " " + (self.area / (key + ".pub")).read_text(encoding="utf-8")

    def write(self, name, value):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(value if isinstance(value, bytes) else value.encode())

    def commit(self, message, who=SEAT, key=None, committer=None):
        self.git("add", "-A")
        signing = ["-c", f"user.signingkey={self.area / key}"] if key else []
        self.git(*signing, "commit", "-q", *(["-S"] if key else []), "-m", message, author=who, committer=committer)
        return self.git("rev-parse", "HEAD")[:7]

    def cli(self, args, who=SEAT, committer=None, tool=None):
        program = [sys.executable, "-I"]
        if sys.pycache_prefix:
            program += ["-X", f"pycache_prefix={sys.pycache_prefix}"]
        result = subprocess.run([*program, str(tool or HERE / "shoalmark.py"), "--root", str(self.root), *args],
                                cwd=self.root, env=environment(who, committer or who), capture_output=True)
        return result.returncode, result.stdout, result.stderr

    def inside(self, args, who, committer):
        out, err = io.StringIO(), io.StringIO()
        with patch.dict(os.environ, environment(who, committer), clear=True), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = fm.main(["--root", str(self.root), *args])
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 1
                if isinstance(exc.code, str):
                    print(exc.code, file=sys.stderr)
        return code, out.getvalue().encode(), err.getvalue().encode()


CHECK = ("--check",)


def cases(r, row):
    """Yield the entry point, expected exit, and text distinguishing this rule from other refusals."""
    def edit(who=SEAT, key=None, committer=None, path=FILE):
        r.write(path, "size = 2\n")
        return r.commit("Change the size", who, key, committer)

    if row in (1, 2, 3, 5, 6, 8, 10, 13, 16, 17, 22):
        if row == 16:
            r.git("switch", "-q", "main")
        sha = edit(OWNER if row in (2, 3, 5, 6, 17) else SEAT, {2: "seat", 5: "owner", 6: "owner"}.get(row),
                   SEAT if row == 6 else None, "sub/kept.toml" if row == 13 else FILE)
        if row == 17:
            yield CHECK, 0, ("each the Owner\'s own commit", "the author and committer only")
        elif row == 5:
            summary = ("1 commit(s) change the files or their list, each the Owner's own commit" if hasattr(fm, "owner_file_verdicts")
                       else "none changes them or their signers file")
            yield CHECK, 0, ("1 commit(s) on", summary)
        elif row in (8, 22):
            yield CHECK, 0, ("none changes them or their signers file",)
        elif row == 10:
            yield ("--queue",), 0, ("wait: TRIAGE.md changed unsigned", sha)
        elif row == 16:
            r.land()
            yield CHECK, 0, ("0 commit(s) on", "none changes them or their signers file")
        else:
            reason = {2: "under an identity of the Owner", 3: "identities, unsigned", 6: "its committer"}.get(row, "its author")
            yield CHECK, 4, (sha, "sub/kept.toml" if row == 13 else FILE, "kept by `owner_files`", reason, fm.GUARD_WAY)
    elif row == 4:
        r.write(SIGNERS, r.signer(PRINCIPAL, "other"))
        edit(OWNER, "other")
        yield CHECK, 4, ("kept by `owner_files`", "in-force signers file does not verify")
        r.git("switch", "-q", "-c", "outside", "main")
        signer = r.area / "outside-signers"
        signer.write_text(r.signer(PRINCIPAL, "other"), encoding="utf-8")
        r.git("config", "gpg.ssh.allowedSignersFile", str(signer))
        edit(OWNER, "other")
        yield CHECK, 4, ("kept by `owner_files`", "in-force signers file must be held")
    elif row == 7:
        r.listed([])
        first = r.commit("Clear the list")
        yield CHECK, 4, (first, "changes which files `owner_files` keeps")
        second = edit()
        yield CHECK, 4, (first, second, FILE, "2 commit(s) change the files or their list, 2 refused")
    elif row == 9:
        r.write(FILE, "size = 3\n")
        r.git("add", FILE)
        message = r.area / "message"
        message.write_text("Change the size\n", encoding="utf-8")
        hook = ("--each-project", "--commit-msg", str(message))
        yield hook, 4, ("refused: this commit", FILE, "its author"), SEAT, SEAT
        yield hook, 4, ("refused: this commit", FILE, "its committer"), OWNER, SEAT
        yield hook, 0, (FILE, "its signature is judged on the commit"), OWNER, OWNER
        if os.name != "nt":
            runner = r.root / ".git/hooks/commit-msg"
            python = [sys.executable, "-I"]
            if sys.pycache_prefix:
                python += ["-X", f"pycache_prefix={sys.pycache_prefix}"]
            line = shlex.join([*python, str(HERE / "shoalmark.py"), "--root", str(r.root), "--each-project", "--commit-msg"])
            runner.write_text(f'#!/bin/sh\nexec {line} "$1"\n', encoding="utf-8")
            runner.chmod(0o755)
            before = r.git("rev-parse", "HEAD")
            attempt = subprocess.run(["git", "commit", "-qm", "Change a size"], cwd=r.root, env=environment(SEAT, SEAT), capture_output=True)
            assert attempt.returncode and b"refused: this commit" in attempt.stderr and r.git("rev-parse", "HEAD") == before
            r.git("-c", f"user.signingkey={r.area / 'owner'}", "commit", "-qS", "-m", "Change a size", author=OWNER)
            yield CHECK, 0, ("each the Owner's own commit",)
    elif row == 11:
        edit(OWNER, "owner")
        r.git("switch", "-q", "-c", "join", "main")
        r.git("merge", "-q", "--no-ff", "--no-edit", "work", author=SEAT)
        summary = "1 commit(s) change the files or their list" if hasattr(fm, "owner_file_verdicts") else "none changes them or their signers file"
        yield CHECK, 0, ("2 commit(s) on", summary)
        r.git("switch", "-q", "-c", "novel", "main")
        r.git("merge", "-q", "--no-ff", "--no-commit", "work")
        r.write(FILE, "size = 3\n")
        sha = r.commit("Choose a new size")
        yield CHECK, 4, (sha, FILE, "that no parent had")
    elif row == 12:
        # Stage a second tree entry even on a case-insensitive working volume.
        oid = r.git("rev-parse", "HEAD:" + FILE)
        r.git("update-index", "--add", "--cacheinfo", f"100644,{oid},org/Bot-Brain.toml")
        r.git("commit", "-q", "-m", "Add another spelling", author=SEAT)
        yield CHECK, 4, ("org/Bot-Brain.toml", FILE, "case or Unicode normalization", "kept by `owner_files`")
    elif row == 14:
        for value in (["../x"], ["/x"], ["a\\b"], [""], "a", ["C:x"], ["a/./b"], ["a", "A"], ["é", "e\u0301"]):
            r.listed(value)
            yield CHECK, 1, ("`owner_files`", "list of quoted" if value == "a" else "repeats" if len(value) == 2 else "relative file path")
    elif row == 15:
        for branch, path, value in (("intent", INTENT, "## The intent\n\nOther words.\n"),
                                    ("signers", SIGNERS, r.signer(PRINCIPAL, "owner") + "# comment\n")):
            r.git("switch", "-q", "-c", branch, "main")
            r.write(path, value)
            sha = r.commit("Edit the " + branch, OWNER, "owner")
            yield CHECK, 4, (sha, "signed as", fm.GUARD_WAY)
    elif row == 18:
        r.git("switch", "-q", "main")
        r.listed(["../invalid"])
        r.commit("Unreadable configuration", OWNER, "owner")
        r.land()
        r.git("switch", "-q", "work")
        sha = edit()
        yield CHECK, 4, (sha, FILE, "files kept by `owner_files` are not known here")
    elif row == 20:
        r.write("sub/kept.toml", "size = 2\n")
        r.git("add", "sub/kept.toml")
        message = r.area / "message"
        message.write_text("Change a size\n", encoding="utf-8")
        yield ("--each-project", "--commit-msg", str(message)), 4, ("refused: this commit", "sub/kept.toml", "its author")
    elif row == 21:
        r.write(INTENT, "## The intent\n\nOther words.\n")
        sha = edit(OWNER, "owner")
        yield CHECK, 4, (sha, "signed as", "1 commit(s) change the files or their list, each the Owner's own commit")
    elif row == 25:
        r.write(INTENT, "## The intent\n\nChanged words.\n")
        r.git("add", INTENT)
        message = r.area / "message"
        message.write_text("Explain `owner_files`\n", encoding="utf-8")
        yield ("--each-project", "--commit-msg", str(message)), 0, ("under the Owner's name", "the hook proves the author only")
    elif row in (26, 27):
        r.git("switch", "-q", "main")
        bad = ('tracker_dir = "../owner_files"\n' + r.config if row == 26 else
               'owner_files = ["policy.toml"]\n' + r.config + "unreadable line\n")
        r.write("shoalmark.toml", bad)
        r.commit("Unreadable configuration", OWNER, "owner")
        r.land()
        r.git("switch", "-q", "work")
        edit()
        ending = "none changes them or their signers file\n" if row == 26 else "files kept by `owner_files` are not known here"
        yield CHECK, 0, (ending,)
    elif row == 23:
        sha = edit()
        yield CHECK, 4, (sha, FILE, "trackers live elsewhere", "1 refused")
    elif row == 24:
        sha = edit(SEAT, "seat")
        yield CHECK, 4, (sha, FILE, "its author", "is not an identity of the Owner")
    elif row == 19:
        r.write(FILE, b"\xff\n")
        r.commit("Binary file", OWNER, "owner")
        r.write(FILE, b"\xfe\n")
        sha = r.commit("Other bytes")
        yield CHECK, 4, (sha, FILE, "1 refused")


def queue(r, who, committer):
    pr = {"number": 1, "headRefName": "work", "headRefOid": r.git("rev-parse", "HEAD"), "baseRefName": "main"}
    with patch.object(fm, "forge_prs", return_value=([pr], "")), patch.object(fm, "forge_closed", return_value=[]), \
            patch.object(fm, "pushed_branches", return_value=[]):
        return r.inside(("--queue",), who, committer)


def queue_process(r):
    """Run the CLI in a child with the forge response supplied as fixture input."""
    program = [sys.executable, "-I"]
    if sys.pycache_prefix:
        program += ["-X", f"pycache_prefix={sys.pycache_prefix}"]
    child = subprocess.run([*program, str(Path(__file__)), "--fixture-queue", str(r.root)], cwd=r.root,
                           env=environment(SEAT, SEAT), capture_output=True)
    return child.returncode, child.stdout, child.stderr


def satisfies(result, code, words):
    actual, out, err = result
    return actual == code and all(w.encode() in out + err for w in words)


def run_checks(*, results=None, rows=range(1, 28), mutants=True):
    results = [] if results is None else results
    with tempfile.TemporaryDirectory(prefix="owner-files-") as tmp:
        for row in rows:
            paths = None if row in (8, 25, 26, 27) else [] if row == 22 else ["sub/kept.toml"] if row in (13, 20) else [FILE]
            r = Repo(Path(tmp) / str(row), paths, signed=row != 17, elsewhere=row == 23)
            for n, (args, code, words, *people) in enumerate(cases(r, row), 1):
                who, committer = people or (SEAT, SEAT)
                def observe():
                    return queue(r, who, committer) if args == ("--queue",) else r.inside(args, who, committer)
                said = observe()
                label = f"R{row}.{n}"
                results.append((label, satisfies(said, code, words), str(said)))
                said = queue_process(r) if args == ("--queue",) else r.cli(args, who, committer)
                results.append((label + " CLI", satisfies(said, code, words), str(said)))
                for name, old, new, numbers in MUTANTS if mutants else ():
                    if (row not in numbers and (row, n) not in numbers) or (row == 9 and n == 4):
                        continue
                    with mutated(name, old, new):
                        broken = observe()
                    results.append((f"{label} mutant {name}", not satisfies(broken, code, words), str(broken)))
    return results


MUTANTS = (
    ("guard_paths", "set(view[7]) if view else set()", "set()", (1, 9, 10)),
    ("owner_file_verdicts", "for who in owners)", "for who in (*owners, 'seat@example.invalid'))", (2,)),
    ("owner_file_verdicts", 'verdict, why = "refused", "the Owner\'s identities, unsigned"', 'verdict, why = "author", ""', (3,)),
    ("owner_file_verdicts", "for who in owners)", "for who in fields[1:2])", (5,)),
    ("owner_file_identity", '("committer", committer)', '("committer", author)', (6,)),
    ("owner_file_changes", "elif now[7] not in", "elif False and now[7] not in", (7,)),
    ("guard_paths", "set(view[7]) if view else set()", "{'org/bot-brain.toml'}", (8,)),
    ("guard_walk", 'if not any(w[0] == "owner_files" for w in rows[n][3])', "", (13,)),
    ("owner_file_verdicts", "elif not any(verified_as(c, who, at) for who in owners):",
     "elif False:", ((4, 1),)),
    ("owner_file_verdicts", 'if closed or not at or not trusted_signers()["rel"]:', 'if closed or not at:', ((4, 2),)),
    ("kept_changes", "had = [b for b in before] or [None]", "had = list(before[:1]) or [None]", ((11, 1),)),
    ("guard_verdicts", "signer.strip() == identity or verified_as(c, identity)", "signer.strip() in owners", (15,)),
    ("triage_guard", 'guard_walk("HEAD", "^" + trunk,', 'guard_walk("HEAD",', (16,)),
    ("owner_file_changes", "variant_changes(files, sorted(paths))", "[]", (12,)),
    ("read_config", 'if "owner_files" in out:', 'if False:', (14,)),
)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--fixture-queue"]:
        repo = Repo.__new__(Repo)
        repo.root = Path(sys.argv[2])
        status, stdout, stderr = queue(repo, SEAT, SEAT)
        sys.stdout.buffer.write(stdout)
        sys.stderr.buffer.write(stderr)
        sys.exit(status)
    selected = [int(arg) for arg in sys.argv[1:] if arg.isdecimal()]
    checks = run_checks(rows=selected or range(1, 28), mutants="--no-mutants" not in sys.argv)
    for label, ok, detail in checks:
        print(f"{'ok' if ok else 'FAIL'} {label}" + ("" if ok else " " + detail))
    sys.exit(int(not all(ok for _, ok, _ in checks)))
