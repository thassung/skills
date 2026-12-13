"""Cross-file checks for claude-env. Run via validate.sh; pass --live to also diff ~/.claude."""
import filecmp
import os
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else Path(__file__).resolve().parent.parent
LIVE = "--live" in sys.argv
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    return m.group(1) if m else ""


skills = {}
for f in sorted(ROOT.glob("skills/*/*/SKILL.md")):
    skills[f.parent.name] = "disable-model-invocation: true" in frontmatter(f)
user_invoked = {n for n, u in skills.items() if u}

# 1. A skill must not load a user-invoked skill: the Skill tool refuses it. Point at its SKILL.md path instead.
for f in sorted(ROOT.glob("skills/*/*/**/*.md")):
    owner = f.relative_to(ROOT).parts[2]
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for u in user_invoked - {owner}:
            if f"skills/{u}/SKILL.md" in line:
                continue
            n = re.escape(u)
            if re.search(rf"Skill tool[^.]*`/?{n}`|[Ii]nvoke `/?{n}`|(?:[Aa]pply|through|of) the \*\*{n}\*\* skill|\*\*{n}\*\* skill appl", line):
                errors.append(f"{f.relative_to(ROOT)}:{i}: loads user-invoked skill '{u}'; read `~/.claude/skills/{u}/SKILL.md` instead")

# 2. README invocation lists must match frontmatter.
readme = (ROOT / "README.md").read_text(encoding="utf-8")
def listed(label):
    m = re.search(rf"\*\*{label}\*\*[^\n]*\n([^\n]+)", readme)
    if not m:
        errors.append(f"README.md: no **{label}** list")
        return set()
    return {s.strip() for s in re.sub(r",? plus all .*$", "", m.group(1)).split(",") if s.strip()}
non_principle = {n for n in skills if not n.startswith("principle-")}
for label, expected in (("Model-invoked", {n for n in non_principle if not skills[n]}), ("User-invoked", {n for n in non_principle if skills[n]})):
    got = listed(label)
    for n in sorted(expected - got):
        errors.append(f"README.md: '{n}' missing from the {label} list")
    for n in sorted(got - expected):
        errors.append(f"README.md: '{n}' is in the {label} list but its frontmatter disagrees")

# 3. Every principle pointer resolves.
for f in [ROOT / "CLAUDE.md", *sorted(ROOT.glob("skills/custom/mode/*.md"))]:
    text = f.read_text(encoding="utf-8")
    names = set(re.findall(r"principle-([a-z]+(?:-[a-z]+)*)", text))
    if f.name == "CLAUDE.md":
        names |= set(re.findall(r"^- \*\*([a-z-]+)\*\* —", text, re.M))
    for n in sorted(names):
        if f"principle-{n}" not in skills:
            errors.append(f"{f.relative_to(ROOT)}: points at principle-{n}, which does not exist")

# 4. The router must be able to reach skills it doesn't name: user-invoked skills are hidden from the model's skill list.
router = (ROOT / "skills/mattpocock/ask-matt/SKILL.md").read_text(encoding="utf-8")
if "~/.claude/skills/*/SKILL.md" not in router:
    errors.append("skills/mattpocock/ask-matt/SKILL.md: lost its 'Anything not named above' fallback that scans ~/.claude/skills/*/SKILL.md")
cheatsheet = (ROOT / "docs/cheatsheet.md").read_text(encoding="utf-8")
for n in sorted(non_principle):
    if not re.search(rf"/{re.escape(n)}\b|`{re.escape(n)}`", cheatsheet):
        errors.append(f"docs/cheatsheet.md: does not name '{n}'")

# 5. Every reference to a skill or agent resolves, so a renamed or unvendored skill fails here and not mid-run.
agents = {f.stem for f in ROOT.glob("agents/*/*.md")}
BUILTIN_AGENTS = {"general-purpose", "Explore", "Plan"}
# Upstream names that verbatim principle files cite but this repo does not vendor.
KNOWN_UNVENDORED = {"typescript-best-practices"}
def resolves(n):
    return n in skills or f"principle-{n}" in skills or n in agents or n in KNOWN_UNVENDORED
for f in [ROOT / "CLAUDE.md", *sorted(ROOT.glob("skills/*/*/**/*.md")), *sorted(ROOT.glob("agents/*/*.md"))]:
    if f.name == "CHANGELOG.md":
        continue
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        refs = [n for seg in re.findall(r"Skill tool[^.\n]*", line) for n in re.findall(r'["`]([a-z][a-z0-9-]+)["`]', seg)]
        refs += re.findall(r"~/\.claude/skills/([a-z0-9-]+)/", line)
        refs += re.findall(r"the \*\*([a-z][a-z0-9-]+)\*\* (?:principle )?skill", line)
        refs += [n for n in re.findall(r'subagent_type: ?"([A-Za-z-]+)"', line) if n not in BUILTIN_AGENTS]
        for n in refs:
            if not resolves(n):
                errors.append(f"{f.relative_to(ROOT)}:{i}: references '{n}', which is not a skill or agent in this repo")

# 6. Context budget: what loads every session stays small. Model-invoked descriptions load in every session's skill list.
ALWAYS_ON_BUDGET = 14_000
always_on = len((ROOT / "CLAUDE.md").read_bytes())
for f in sorted(ROOT.glob("skills/*/*/SKILL.md")):
    if not skills[f.parent.name]:
        m = re.search(r"^description:\s*(.*)$", frontmatter(f), re.M)
        always_on += len(m.group(1).encode("utf-8")) if m else 0
if always_on > ALWAYS_ON_BUDGET:
    errors.append(f"always-on context is {always_on} bytes (CLAUDE.md + model-invoked descriptions), over the {ALWAYS_ON_BUDGET}-byte budget")

# 7. Agents: frontmatter name matches the file, and the manifest tracks each one.
import json
manifest_agents = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")).get("agents", {})
for f in sorted(ROOT.glob("agents/*/*.md")):
    m = re.search(r"^name:\s*(\S+)", frontmatter(f), re.M)
    if not m or m.group(1) != f.stem:
        errors.append(f"{f.relative_to(ROOT)}: frontmatter name must be '{f.stem}'")
    if f.stem not in manifest_agents:
        errors.append(f"manifest.json: agent '{f.stem}' missing from \"agents\"")

# 8. --live: the deployed copy matches the repo.
if LIVE:
    target = Path.home() / ".claude"
    def same_tree(a, b):
        c = filecmp.dircmp(a, b)
        if c.left_only or c.right_only or c.funny_files:
            return False
        if filecmp.cmpfiles(a, b, c.common_files, shallow=False)[1:] != ([], []):
            return False
        return all(same_tree(Path(a) / d, Path(b) / d) for d in c.common_dirs)
    for src in sorted(ROOT.glob("skills/*/*/")):
        dst = target / "skills" / src.name
        if not dst.is_dir():
            errors.append(f"live: {src.name} not deployed")
        elif (dst / src.name).is_dir():
            errors.append(f"live: {src.name} has a nested copy at {dst / src.name}")
        elif not same_tree(src, dst):
            errors.append(f"live: {src.name} differs from the repo")
    for src in sorted(ROOT.glob("agents/*/*.md")):
        dst = target / "agents" / src.name
        if not dst.is_file():
            errors.append(f"live: agent {src.stem} not deployed")
        elif not filecmp.cmp(src, dst, shallow=False):
            errors.append(f"live: agent {src.stem} differs from the repo")
    if not filecmp.cmp(ROOT / "CLAUDE.md", target / "CLAUDE.md", shallow=False):
        errors.append("live: CLAUDE.md differs from the repo")

for e in errors:
    print(f"FAIL: {e}")
sys.exit(1 if errors else 0)
