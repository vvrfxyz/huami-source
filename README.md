# huami1314 + hotd0g / worse_query 生态 — 非官方 AltStore / LiveContainer 源

把 `huami1314` 的 App 以及 GitHub 上适合 **iOS 27.0.1** 的 hotd0g / worse_query（含 blobswap）生态 App 的 Release IPA 整理成 AltStore 源格式。

- **源地址（LiveContainer → 源 → +）**：
  `https://raw.githubusercontent.com/vvrfxyz/huami-source/main/apps.json`
- Deep link：
  `livecontainer://source?url=https%3A%2F%2Fraw.githubusercontent.com%2Fvvrfxyz%2Fhuami-source%2Fmain%2Fapps.json`
- 下载链接直连各项目官方 GitHub Release，不经二次打包。
- `apps.json` 由 GitHub Actions 每日自动重新生成（也可在 Actions 页手动 `workflow_dispatch`）；有新版本时自动 commit，LiveContainer 刷新源即可看到。

## 收录 App

| App | Bundle ID | 仓库 | 漏洞链 / 说明 |
|---|---|---|---|
| Facet | `com.huami.facet` | huami1314/Facet | hotd0g |
| WCLab | `com.huami.wclab` | huami1314/WCLab | hotd0g / worse_query |
| BattLab | `com.huami.battlab` | huami1314/BattLab | hotd0g |
| GestaltX | `com.huami.gestultx` | huami1314/GestaltX | worse_query（需 App Group） |
| WQFiles | `cz.kolbi.wqfiles` | kolbicz/WQFiles | worse_query（iOS 26–27）/ hotd0g 回退 |
| Samae | `com.hitori.samae` | Mikasa-san/Samae | hotd0g / blobswap（需 iOS 26+） |
| 液态玻璃助手 | `com.zhosix.glass` | zhosix/LiquidGlassHelper | hotd0g |
| Flake | `xyz.squair.Flake` | squairdev/Flake | blobswap（建议 LC / 免费证书） |
| Placard | `me.ssus.placard` | LinkPass888/placard | hotd0g 默认 / worse_query |
| ResSet 27 | `com.jondie.resset27` | Jond-ie/ResSet27 | hotd0g |
| HDManager | `mumu.pduola.HDManager` | hseons/HDManager | hotd0g |
| Filza-27 | `com.ahmedm.filza27` | AldeabAhmed/Filza-27 | hotd0g / blobswap |
| Terminal_Jailed | `com.jbjf.terminal_jailed_light` | jbjfnb666/Terminal_Jailed | hotd0g / worse_query（light IPA 约 1.15 GB） |
| HotSkins | `com.example.hotskin` | Dbxnzx/Hotskins | hotd0g |
| CarrierSwitch | `com.aaron.carrierswitch` | campsv/CarrierSwitch | hotd0g-only 变体（风险自负） |

> 这些 App 都会改系统或其他 App 的私有数据，只装 README 明确支持当前 iOS 版本的；装之前请先看各项目 README。
