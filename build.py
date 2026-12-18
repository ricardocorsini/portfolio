"""Generate and check the static pages and both language-specific résumés."""
from pathlib import Path
from subprocess import run
from sys import executable

ROOT = Path(__file__).resolve().parent

if __name__ == "__main__":
    for filename in ("src/site.py", "src/resume.py", "tests/check.py"):
        run([executable, filename], cwd=ROOT, check=True)
    for filename in ("dist/init.js", "dist/page.js"):
        run(["node", "--check", filename], cwd=ROOT, check=True)
