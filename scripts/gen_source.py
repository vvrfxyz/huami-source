#!/usr/bin/env python3
"""Generate an AltStore / LiveContainer source JSON from huami1314 GitHub Releases.

Only depends on the Python standard library. Output is deterministic so the
workflow only commits when a new release (or metadata change) actually appears.
"""
import json
import os
import sys
import urllib.error
import urllib.request

APPS = [
    {
        "repo": "huami1314/Facet",
        "name": "Facet",
        "bundleIdentifier": "com.huami.facet",
        "subtitle": "iOS 钱包卡面、状态栏与系统自定义工具",
        "icon": "https://raw.githubusercontent.com/huami1314/Facet/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#1C1C1E",
        "desc": "Facet 是 iOS 系统自定义工具：自定义钱包卡片图案、主屏图标与角标、状态栏（双卡运营商文字、信号格、时钟文字、电量百分比、Wi‑Fi）、相机开关、通话录音提示音静音、快捷指令/App Intents，以及 iOS 18+ 控制中心组件。支持 iOS 16.0–27.3，无需 App Group 或配对文件。",
    },
    {
        "repo": "huami1314/WCLab",
        "name": "WCLab",
        "bundleIdentifier": "com.huami.wclab",
        "subtitle": "在 iPhone 上开关微信灰度实验",
        "icon": "https://raw.githubusercontent.com/huami1314/WCLab/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#07C160",
        "desc": "WCLab（微信实验室）不注入、不重签、不越狱，通过修改微信本地灰度实验缓存（WCABTestConfig / WCCC）来开关微信灰度功能。支持远程清单同步、WCCC/Base64/JSON 配置导入导出、键值浏览编辑、写入前自动备份、微信热更新管理、多开/多账号支持，默认使用 hotd0g 逃逸通道，可切换 worse_query。需要 iOS 16.0+。",
    },
    {
        "repo": "huami1314/BattLab",
        "name": "BattLab",
        "bundleIdentifier": "com.huami.battlab",
        "subtitle": "手机端电池底层遥测体检",
        "icon": "https://raw.githubusercontent.com/huami1314/BattLab/main/Sources/Assets.xcassets/AppIcon.appiconset/icon-1024.png",
        "tint": "#34C759",
        "desc": "BattLab 读取 iOS Analytics 日志，纯只读分析电池健康：真实容量保持率、循环次数、电芯内阻（Ra）、满充/原始/设计容量、Qmax、BatterySerialChanged、异常关机与安全事件计数，以及容量历史与每日充电区间。支持 iOS 15.0–27.3 RC，经 hotd0g 获取 mobile Library 只读沙盒扩展，可自签名、无需 App Group。",
    },
]


def get_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "huami-source-generator"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch_releases(repo, max_releases=3):
    releases = get_json(f"https://api.github.com/repos/{repo}/releases?per_page={max_releases}")
    out = []
    for rel in releases:
        ipa = None
        for asset in rel.get("assets", []):
            name = asset["name"].lower()
            if name.endswith(".ipa") and not name.endswith(".tipa"):
                ipa = asset
                break
        if not ipa:
            continue
        out.append({
            "tag": rel["tag_name"],
            "version": rel["tag_name"].lstrip("vV"),
            "date": rel["published_at"].replace("+00:00", "Z"),
            "body": (rel.get("body") or "").strip() or rel["tag_name"],
            "url": ipa["browser_download_url"],
            "size": ipa["size"],
        })
    return out


def main():
    apps = []
    for info in APPS:
        releases = fetch_releases(info["repo"])
        if not releases:
            print(f"warning: no IPA release found for {info['repo']}", file=sys.stderr)
            continue
        versions = [{
            "version": r["version"],
            "buildNumber": r["version"],
            "date": r["date"],
            "localizedDescription": r["body"],
            "downloadURL": r["url"],
            "size": r["size"],
        } for r in releases]
        latest = releases[0]
        apps.append({
            "name": info["name"],
            "bundleIdentifier": info["bundleIdentifier"],
            "developerName": "huami1314",
            "subtitle": info["subtitle"],
            "localizedDescription": info["desc"],
            "iconURL": info["icon"],
            "tintColor": info["tint"],
            "category": "utilities",
            "screenshots": [],
            "version": latest["version"],
            "versionDate": latest["date"],
            "versionDescription": latest["body"],
            "downloadURL": latest["url"],
            "size": latest["size"],
            "versions": versions,
        })
        print(f"{info['repo']}: {latest['tag']} ({len(versions)} versions)")

    if not apps:
        print("error: no apps generated", file=sys.stderr)
        return 1

    source = {
        "name": "huami1314 Apps (非官方镜像)",
        "identifier": "com.local.huami1314.mirror.source",
        "subtitle": "Facet · WCLab · BattLab 非官方 AltStore 源",
        "description": "把 huami1314 的 Facet / WCLab / BattLab GitHub Release IPA 整理成 AltStore 源格式；下载链接直连官方 GitHub Release，不经二次打包。由 GitHub Actions 每日自动同步。",
        "iconURL": APPS[0]["icon"],
        "website": "https://github.com/huami1314",
        "tintColor": "#1C1C1E",
        "featuredApps": [a["bundleIdentifier"] for a in apps],
        "apps": apps,
    }

    out_path = sys.argv[1] if len(sys.argv) > 1 else "apps.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(source, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"wrote {out_path} ({len(apps)} apps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
