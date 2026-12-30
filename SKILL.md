---
name: link-downloader
description: Guide installing upstream link-downloader (MoyerZhang-Claude/link-downloader) and checking its latest release. Use only when user explicitly wants to download from a share link or asks to install/update link-downloader. Do not trigger on bare links in normal chat, summarising, or research.
---

# Link Downloader (Muse plugin)

Upstream: https://github.com/MoyerZhang-Claude/link-downloader (GPL-3.0, Windows + Android).
This plugin only guides installation; it does not bundle or redistribute upstream binaries.

## Steps
1. Check latest version: `python3 scripts/check_latest.py`
2. Give user the official release page / asset link for their platform (Windows setup exe / Android apk). Mirror links only if listed in upstream release notes.
3. User installs themselves; never ask for account passwords, cookies, or tokens. For sites needing login, user logs in inside the upstream app themselves.
4. Only download content user has rights to; respect site terms and copyright.

## Notes
- No token needed for version check (public GitHub API, rate-limited).
- If API fails, fall back to upstream Releases page.
