# Assets

- `logo.svg`: the logo master (chevron, block and foundation bar, brand blue #1E44C8 on cream #F5F4EE). Edit this one.
- `logo.png`: 1024×1024 export of the logo, for X, a Custom GPT or a Gem.
- `social-preview.png`: 1280×640 card uploaded as the GitHub social preview (repo Settings → General → Social preview).
- `infographic.webp`: the README infographic.

Keep every file under 256 KiB (the Claude directory holds larger files for manual review).
Rebuild the infographic from a full-size PNG export with: `cwebp -q 82 -resize 1440 0 infographic.png -o infographic.webp`

The Claude directory listing icon is `plugin/.claude-plugin/icon.png` (blue PT square). The directory locked it at first submission, so changing that file does not change the listing.
