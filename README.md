# link-downloader-muse-plugin

Muse 技能插件：引导安装上游「链接解析下载器」[MoyerZhang-Claude/link-downloader](https://github.com/MoyerZhang-Claude/link-downloader)，并检查最新版。

- 上游支持 Windows + Android，粘贴分享链接下载视频/图片/文件（以 上游说明为准）。
- 本仓库**不打包、不分发**上游二进制，只提供 SKILL 引导和查版本脚本；上游为 GPL-3.0。
- 仅下载你有权保存的内容，遵守各站点条款与版权。

## 用法
```bash
python3 scripts/check_latest.py   # 输出最新 tag、release 页和资产链接
```
把 `SKILL.md` 放入你的 Muse 自定义技能目录即可。

## License
MIT (this plugin). Upstream: GPL-3.0.
