# Changelog

## 1.3.2
- Skill description uses single quotes inside, so ChatGPT and other tools no longer show stray backslashes.
- check.py rejects a backslash in the skill description.

## 1.3.1
- Plugin moved into its own `plugin/` folder (Markdown and JSON only) so it passes the Claude directory's file checks; the skill now lives at `plugin/skills/powerful-thinking/`.
- README install section split into "For everyone" and "For developers", with a copyable prompt for any AI chat.
- Infographic shrunk to a 127 KiB WebP, under the Claude directory's 256 KiB limit.
- check.py also checks the README prompt matches the prompt file and that no file is over 256 KiB.

## 1.3.0
- Install from Claude Code with `/plugin marketplace add MinervaXTech/powerful-thinking`.
- One-click `.skill` download from the latest GitHub Release, built automatically on each tag.
- CI checks the skill frontmatter, version numbers and reference links on every PR.
- Repo address corrected to `MinervaXTech/powerful-thinking`.
- Initial public release.
