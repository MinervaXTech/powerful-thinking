# Releasing

1. Bump the version in all three places, which must match:
   - `plugin/skills/powerful-thinking/SKILL.md` (`metadata.version`)
   - `plugin/.claude-plugin/plugin.json` (`version`)
   - `.claude-plugin/marketplace.json` (`plugins[0].version`)
2. Add an entry to `CHANGELOG.md`.
3. Run `python scripts/check.py` locally.
4. Merge to `main`, then tag and push:
   ```bash
   git tag v1.3.0 && git push origin v1.3.0
   ```
   The Release workflow checks the tag matches the version, builds `powerful-thinking.skill`, and publishes it as a GitHub Release. The README's download link always points to the latest release.
