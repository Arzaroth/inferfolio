# DEC-20261218-29d139 Expose the project skills to other agents through symlinks

**Kind** Rule

**Status** active

**Who** The shared new-repo template requires it. The maintainer added the links in da10a57 when adopting the template.

**When** 2026-12-16

**What** `.claude/skills/<name>/SKILL.md` holds each project skill. `.agents/skills/<name>` is a relative symlink to that directory for brain and release.

**Why** Claude Code reads `.claude/skills` while other agents read `.agents/skills`. One canonical copy linked into both keeps every agent on the same instructions, which is what the commit "share agent instructions" set out to do.

**Where** `.agents/skills/*`

**Tests** No automated check verifies that the links resolve. `.repo/brain.py` only treats directory symlinks as path aliases when it validates documentation paths.

**Evidence** Commit da10a57, "share agent instructions and enforce mapped brain updates", added both links with AGENTS.md as the shared instructions. The new-repo template says to link brain and release into `.agents/skills/` with relative symlinks, or short Markdown entry points where a host forbids symlinks.

**Revisit** When the hosting or an agent stops following symlinks, or a skill is added or removed.
