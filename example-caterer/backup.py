"""Run after updating Blue Table's curated pages and offline screen."""
from pathlib import Path
import subprocess, json, re
root = Path(__file__).resolve().parent
repo = "dana-example/blue-table-brain"
url = "https://github.com/" + repo + ".git"

def run(*cmd):
    return subprocess.check_output(cmd, cwd=root, text=True).strip()

def git(*args):
    return run("git", *args)

if git("branch", "--show-current") != "main" or git("remote","get-url","--push","--all","origin") != url:
    raise SystemExit("Check branch and destination before backup")
if git("diff","--cached","--name-only"):
    raise SystemExit("Review existing staged changes first")
files = ["Blue Table.html", *sorted(str(p.relative_to(root)) for p in (root/"Brain").glob("*.md"))]
for name in files:
    path = root/name
    if path.resolve() != path or re.search(r'(?i)(password|secret|token|api.key|door code)\s*(?:[:=]|is\b)|gh[pousr]_|github_pat_|sk-[a-zA-Z0-9]{15}|BEGIN .*PRIVATE KEY|(?:\d[ -]?){13,19}',path.read_text()):
        raise SystemExit("Review before backup: "+name)
if json.loads(run("gh","repo","view",repo,"--json","visibility"))["visibility"] != "PRIVATE":
    raise SystemExit("Private visibility required")
remote = git("ls-remote",url,"refs/heads/main").split()[0]
if remote != git("rev-parse","HEAD"):
    raise SystemExit("Local and remote history differ. Review before backup.")
git("add","--",*files)
if git("diff","--cached","--name-only"):
    git("-c","user.name=dana-example","-c","user.email=dana-example@users.noreply.github.com","commit","-m","Update Blue Table private backup")
    git("push","origin","main")
if git("ls-remote",url,"refs/heads/main").split()[0] != git("rev-parse","HEAD"):
    raise SystemExit("Could not confirm backup")
print("Verified",git("rev-parse","--short","HEAD"))
