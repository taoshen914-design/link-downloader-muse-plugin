#!/usr/bin/env python3
"""Check latest release of upstream link-downloader. Stdlib only, no token."""
import json, sys, urllib.request, urllib.error
API="https://api.github.com/repos/MoyerZhang-Claude/link-downloader/releases/latest"
def main():
    req=urllib.request.Request(API,headers={"Accept":"application/vnd.github+json","User-Agent":"link-downloader-muse-plugin"})
    try:
        with urllib.request.urlopen(req,timeout=15) as r:
            d=json.load(r)
    except (urllib.error.URLError,TimeoutError,json.JSONDecodeError) as e:
        print(f"error: {e}",file=sys.stderr); return 1
    print(d.get("tag_name","unknown"))
    print(d.get("html_url",""))
    for a in d.get("assets",[]):
        print(f"{a.get('name','')} {a.get('browser_download_url','')}")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
