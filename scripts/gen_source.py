#!/usr/bin/env python3
"""Generate an AltStore / LiveContainer source JSON from GitHub Releases.

Curated list of iOS 27.0.1-compatible apps from the hotd0g / worse_query
(and sibling blobswap) sandbox-escape ecosystem, plus huami1314's apps.
Only depends on the Python standard library. Output is deterministic so the
workflow only commits when a new release (or metadata change) appears.
"""
import json
import os
import re
import sys
import urllib.request

# `asset` is a full-match regex selecting the sideload IPA from each release's assets.
APPS = [
    {
        "repo": "huami1314/Facet",
        "name": "Facet",
        "bundleIdentifier": "com.huami.facet",
        "subtitle": "iOS 钱包卡面、状态栏与系统自定义工具",
        "icon": "https://raw.githubusercontent.com/huami1314/Facet/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#1C1C1E",
        "asset": r"Facet_[^/]+\.ipa",
        "desc": "Facet 是 iOS 系统自定义工具：自定义钱包卡片图案、主屏图标与角标、状态栏（双卡运营商文字、信号格、时钟文字、电量百分比、Wi‑Fi）、相机开关、通话录音提示音静音、快捷指令/App Intents，以及 iOS 18+ 控制中心组件。支持 iOS 16.0–27.3，无需 App Group 或配对文件。",
    },
    {
        "repo": "huami1314/WCLab",
        "name": "WCLab",
        "bundleIdentifier": "com.huami.wclab",
        "subtitle": "在 iPhone 上开关微信灰度实验",
        "icon": "https://raw.githubusercontent.com/huami1314/WCLab/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#07C160",
        "asset": r"WCLab_[^/]+\.ipa",
        "desc": "WCLab（微信实验室）不注入、不重签、不越狱，通过修改微信本地灰度实验缓存（WCABTestConfig / WCCC）来开关微信灰度功能。支持远程清单同步、WCCC/Base64/JSON 配置导入导出、键值浏览编辑、写入前自动备份、微信热更新管理、多开/多账号支持，默认使用 hotd0g 逃逸通道，可切换 worse_query。需要 iOS 16.0+。",
    },
    {
        "repo": "huami1314/BattLab",
        "name": "BattLab",
        "bundleIdentifier": "com.huami.battlab",
        "subtitle": "手机端电池底层遥测体检",
        "icon": "https://raw.githubusercontent.com/huami1314/BattLab/main/Sources/Assets.xcassets/AppIcon.appiconset/icon-1024.png",
        "tint": "#34C759",
        "asset": r"BattLab_[^/]+\.ipa",
        "desc": "BattLab 读取 iOS Analytics 日志，纯只读分析电池健康：真实容量保持率、循环次数、电芯内阻（Ra）、满充/原始/设计容量、Qmax、BatterySerialChanged、异常关机与安全事件计数，以及容量历史与每日充电区间。支持 iOS 15.0–27.3 RC，经 hotd0g 获取 mobile Library 只读沙盒扩展，可自签名、无需 App Group。",
    },
    {
        "repo": "huami1314/GestaltX",
        "name": "GestaltX",
        "bundleIdentifier": "com.huami.gestultx",
        "subtitle": "iOS 27 MobileGestalt 设备能力编辑器",
        "icon": "https://raw.githubusercontent.com/huami1314/GestaltX/main/GestaltX/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#0A84FF",
        "asset": r"GestaltX_[^/]+\.ipa",
        "desc": "GestaltX 是 MobileGestalt 编辑器（iOS 27.0–27.3 beta 1）：地区码/销售地区修改、灵动岛/AOD/Apple Intelligence 等设备预设、CacheExtra 字段编辑、备份与恢复，以及 Face ID 恢复等修复。走 worse_query，签名时必须保留可用的 App Group（AltStore/SideStore/Feather 默认支持；LiveContainer 下可能受签名限制）。",
    },
    {
        "repo": "kolbicz/WQFiles",
        "name": "WQFiles",
        "bundleIdentifier": "cz.kolbi.wqfiles",
        "subtitle": "文件浏览器 · App 数据管理 · 缓存清理",
        "icon": "https://raw.githubusercontent.com/kolbicz/WQFiles/main/icons/AppIcon1024.png",
        "tint": "#5E5CE6",
        "asset": r"WQFiles\.ipa",
        "desc": "WQ Files 是 iOS 15–27 的文件浏览器、App 数据管理器和缓存清理工具：iOS 26–27 走 worse_query，iOS 15–18 与 27.3 beta 2+ 自动回退 hotd0g，免越狱、无需内核对漏洞。可浏览其他 App 容器、管理 App 数据、清理缓存。",
    },
    {
        "repo": "Mikasa-san/Samae",
        "name": "Samae",
        "bundleIdentifier": "com.hitori.samae",
        "subtitle": "免越狱 iOS 定制工具箱（iOS 26–27.3）",
        "icon": "https://raw.githubusercontent.com/Mikasa-san/Samae/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#FF375F",
        "asset": r"Samae-v[^/]+\.ipa",
        "desc": "Samae 是免越狱 iOS 定制工具箱（iOS 26.0+）：自定义 App 图标与图标主题（支持在线主题源）、动态壁纸、锁屏密码主题、主屏预设、角标、状态栏、隐藏系统开关（液态玻璃、动画等）与设备限制开关，全部支持自动备份。基于 hotd0g / blobswap，部分工具需要 App Group。",
    },
    {
        "repo": "zhosix/LiquidGlassHelper",
        "name": "液态玻璃助手",
        "bundleIdentifier": "com.zhosix.glass",
        "subtitle": "给常用 App 打开液态玻璃界面",
        "icon": "https://raw.githubusercontent.com/zhosix/LiquidGlassHelper/main/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png",
        "tint": "#0A84FF",
        "asset": r"LiquidGlassHelper-[^/]+\.ipa",
        "desc": "液态玻璃助手（LiquidGlassHelper）在非 iPhone Duo 的直板机上，用数据层方式为微信、QQ、X、微博、淘宝、小红书、哔哩哔哩、大众点评、TikTok 打开液态玻璃界面。不注入、不重签、不越狱，只改 App 本地实验/灰度配置。支持 iOS 26.0–27.3 (RC)，README 明确支持 LiveContainer 安装。",
    },
    {
        "repo": "squairdev/Flake",
        "name": "Flake",
        "bundleIdentifier": "xyz.squair.Flake",
        "subtitle": "blobswap 壁纸应用",
        "icon": "https://raw.githubusercontent.com/squairdev/Flake/main/Flake.png",
        "tint": "#FF9F0A",
        "asset": r"Flake\.ipa",
        "desc": "Flake 是简单的 blobswap 壁纸应用，支持 iOS 17.0–27.3：浏览壁纸库、应用壁纸、导入视频等。作者建议使用免费开发者证书或 LiveContainer 安装（付费证书可能不工作）。",
    },
    {
        "repo": "LinkPass888/placard",
        "name": "Placard",
        "bundleIdentifier": "me.ssus.placard",
        "subtitle": "PosterBoard 动态壁纸浏览与制作",
        "icon": "https://raw.githubusercontent.com/LinkPass888/placard/main/docs/images/app-icon.png",
        "tint": "#BF5AF2",
        "asset": r"placard-v[^/]+-unsigned\.ipa",
        "desc": "Placard 可在 iOS 18+ 上浏览、创建、安装和管理 PosterBoard 壁纸：社区壁纸、导入 .tendies 包、用最长 12 秒的视频制作动态壁纸、查看/删除已安装壁纸。内置 hotd0g（默认，iOS 15–27.3，无需 App Group）和 worse_query（iOS 26+，需 App Group）两条通道，可在设置里切换。",
    },
    {
        "repo": "Jond-ie/ResSet27",
        "name": "ResSet 27",
        "bundleIdentifier": "com.jondie.resset27",
        "subtitle": "iOS 27 自定义屏幕分辨率",
        "icon": "https://raw.githubusercontent.com/Jond-ie/ResSet27/main/icon.png",
        "tint": "#9D8DF1",
        "asset": r"ResSet27-unsigned\.ipa",
        "desc": "ResSet 27 是实验性的 iOS 27 分辨率修改工具（ResSet16 移植并适配 hotd0g）：按当前设备预设或手动设置宽高（可锁定比例），在 App 内写入偏好并 respring 生效，可一键重置为原生分辨率。支持 iOS 17–27，已在 iPhone 17e / iOS 27.0.1 测试。",
    },
    {
        "repo": "hseons/HDManager",
        "name": "HDManager",
        "bundleIdentifier": "mumu.pduola.HDManager",
        "subtitle": "App 数据管理 · 备份 · 缓存清理",
        "icon": "https://raw.githubusercontent.com/hseons/HDManager/main/HDManager/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png",
        "tint": "#30D158",
        "asset": r"HDmanager-[^/]+\.ipa",
        "desc": "HDmanager 是基于 hotd0g 的 App 数据管理器、备份工具与按 App 缓存清理工具（iOS 16.0–27.3 RC）：直接列出 App 数据容器并测大小、导出/恢复可校验的 .wqbackup 备份包（带安全备份、写入后校验与回滚）、清理 Library/Caches 与 tmp、浏览 App 容器文件。",
    },
    {
        "repo": "AldeabAhmed/Filza-27",
        "name": "Filza-27",
        "bundleIdentifier": "com.ahmedm.filza27",
        "subtitle": "Filza 文件管理器（iOS 27 适配版）",
        "icon": "https://raw.githubusercontent.com/AldeabAhmed/Filza-27/main/icon.png",
        "tint": "#FF453A",
        "asset": r"Filza-27\.ipa",
        "desc": "Filza-27 是适配 iOS 27 的 Filza Jailed：通过 hotd0g / blobswap 获得对 mobile 所属 /private/var 路径的读写权限，可读写 App 容器、App Groups、Media 与 Library；root 所属路径仍然不可访问。无需越狱和 root。",
    },
    {
        "repo": "jbjfnb666/Terminal_Jailed",
        "name": "Terminal_Jailed",
        "bundleIdentifier": "com.jbjf.terminal_jailed_light",
        "subtitle": "免越狱 NewTerm 风格终端（a-Shell 运行时）",
        "icon": "https://raw.githubusercontent.com/jbjfnb666/Terminal_Jailed/main/Terminal_Jailed/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
        "tint": "#64D2FF",
        "asset": r"Terminal_Jailed-light\.ipa",
        "desc": "Terminal_Jailed 是免越狱的 NewTerm 风格终端工作区（iOS 18+，hotd0g / worse_query）：内置完整 a-Shell 运行时（Python 3.13、Perl、Node、FFmpeg、Vim、Helix、git、OpenSSH、curl、tar、jq 等 500+ 框架与 800+ 命令）、Swift/Clang 编译工具链、SSH/SFTP、文件管理。注意 light IPA 约 1.15 GB。",
    },
    {
        "repo": "Dbxnzx/Hotskins",
        "name": "HotSkins",
        "bundleIdentifier": "com.example.hotskin",
        "subtitle": "Apple Wallet 卡面皮肤（hotd0g）",
        "icon": "https://raw.githubusercontent.com/Dbxnzx/Hotskins/main/hotskin/HotSkin/Sources/Icon1024.png",
        "tint": "#FFD60A",
        "asset": r"Skins\.ipa",
        "desc": "HotSkins 是 AirCard-iOS 的 hotd0g 移植版：自定义 Apple Wallet 卡片外观，无需越狱、电脑、配对文件或本地 VPN，直接基于 hotd0g 沙盒逃逸工作。需要设备处于 hotd0g 支持的系统范围（iOS 15.0–27.3 RC）。",
    },
    {
        "repo": "campsv/CarrierSwitch",
        "name": "CarrierSwitch",
        "bundleIdentifier": "com.aaron.carrierswitch",
        "subtitle": "双卡 Carrier Bundle 符号链接切换（风险自负）",
        "icon": "https://raw.githubusercontent.com/campsv/CarrierSwitch/main/CarrierSwitch/Assets.xcassets/AppIcon.appiconset/AppIcon1024.png",
        "tint": "#8E8E93",
        "asset": r"CarrierSwitch-hotd0g-only\.ipa",
        "desc": "CarrierSwitch 是双卡 iPhone 的 Carrier Bundle 符号链接切换工具：选择卡 1 或卡 2，备份 CarrierNBundle.bundle 符号链接后指向 CMCC、CMHK、CTM 或 NonPublicNetwork，回读校验，重启生效；内嵌 worse_query + hotd0g（本源收录 hotd0g-only 版，免 App Group）。外卡测速专项工具，有风险，使用前请看 README。",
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


def fetch_releases(repo, asset_pattern, max_releases=3):
    releases = get_json(f"https://api.github.com/repos/{repo}/releases?per_page={max_releases + 5}")
    pattern = re.compile(asset_pattern)
    out = []
    for rel in releases:
        ipa = None
        for asset in rel.get("assets", []):
            if pattern.fullmatch(asset["name"]):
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
        if len(out) >= max_releases:
            break
    return out


def main():
    apps = []
    for info in APPS:
        releases = fetch_releases(info["repo"], info["asset"])
        if not releases:
            print(f"warning: no matching IPA release found for {info['repo']}", file=sys.stderr)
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
            "developerName": info["repo"].split("/")[0],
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
        print(f"{info['repo']}: {latest['tag']} ({len(versions)} versions, {latest['size']} bytes)")

    if not apps:
        print("error: no apps generated", file=sys.stderr)
        return 1

    source = {
        "name": "huami1314 + hotd0g/worse_query 生态 (非官方镜像)",
        "identifier": "com.local.huami1314.mirror.source",
        "subtitle": "huami1314 · hotd0g / worse_query 生态 App 非官方 AltStore 源",
        "description": "整理 huami1314 的 Facet / WCLab / BattLab / GestaltX 以及 GitHub 上适合 iOS 27.0.1 的 hotd0g / worse_query（含 blobswap）生态 App 的 Release IPA；下载链接直连各项目官方 GitHub Release，不经二次打包。由 GitHub Actions 每日自动同步。",
        "iconURL": APPS[0]["icon"],
        "website": "https://github.com/vvrfxyz/huami-source",
        "tintColor": "#1C1C1E",
        "featuredApps": ["com.huami.facet", "com.huami.wclab", "com.huami.battlab"],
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
