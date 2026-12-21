# 免越狱工具箱源 — hotd0g / worse_query / blobswap 生态（非官方 AltStore / LiveContainer 源）

收集 GitHub 上适合 **iOS 27.0.1** 的 hotd0g / worse_query / blobswap 免越狱生态 App 的 Release IPA，整理成 AltStore 源格式。

- **源地址（LiveContainer → 源 → +）**：
  `https://raw.githubusercontent.com/vvrfxyz/huami-source/main/apps.json`
- Deep link：
  `livecontainer://source?url=https%3A%2F%2Fraw.githubusercontent.com%2Fvvrfxyz%2Fhuami-source%2Fmain%2Fapps.json`
- 下载链接直连各项目官方 GitHub Release，不经二次打包。
- `apps.json` 由 GitHub Actions 每日自动重新生成（也可在 Actions 页手动 `workflow_dispatch`）；有新版本时自动 commit，LiveContainer 刷新源即可看到。

## 收录 App（34 个）

### huami1314 系列
| App | Bundle ID | 仓库 | 漏洞链 / 说明 |
|---|---|---|---|
| Facet | `com.huami.facet` | huami1314/Facet | hotd0g |
| WCLab | `com.huami.wclab` | huami1314/WCLab | hotd0g / worse_query |
| BattLab | `com.huami.battlab` | huami1314/BattLab | hotd0g |
| GestaltX | `com.huami.gestultx` | huami1314/GestaltX | worse_query（需 App Group） |

### hotd0g / worse_query / blobswap 生态
| App | Bundle ID | 仓库 | 漏洞链 / 说明 |
|---|---|---|---|
| WQFiles | `cz.kolbi.wqfiles` | kolbicz/WQFiles | worse_query / hotd0g 回退 |
| Samae | `com.hitori.samae` | Mikasa-san/Samae | hotd0g / blobswap（iOS 26+） |
| 液态玻璃助手 | `com.zhosix.glass` | zhosix/LiquidGlassHelper | hotd0g |
| Flake | `xyz.squair.Flake` | squairdev/Flake | blobswap |
| Placard | `me.ssus.placard` | LinkPass888/placard | hotd0g 默认 / worse_query |
| ResSet 27 | `com.jondie.resset27` | Jond-ie/ResSet27 | hotd0g |
| HDManager | `mumu.pduola.HDManager` | hseons/HDManager | hotd0g |
| WQManager | `mumu.pduola.WQManager` | hseons/WQManager | worse_query |
| Filza-27 | `com.ahmedm.filza27` | AldeabAhmed/Filza-27 | hotd0g / blobswap |
| Terminal_Jailed | `com.jbjf.terminal_jailed_light` | jbjfnb666/Terminal_Jailed | hotd0g / worse_query（light IPA 约 1.15 GB） |
| HotSkins | `com.example.hotskin` | Dbxnzx/Hotskins | hotd0g |
| AirCard Next | `org.aircards.next` | aircards-org/AirCard-Next | hotd0g |
| AirBeep | `com.linkpass888.airbeep` | LinkPass888/AirBeep | hotd0g |
| CarCanvas | `com.carcanvas.wq` | LinkPass888/CarCanvas | hotd0g |
| CarrierSwitch | `com.aaron.carrierswitch` | campsv/CarrierSwitch | hotd0g-only 变体（风险自负） |
| Regitela | `com.ichitaso.regitela` | ichitaso/Regitela | worse_query（需 App Group） |
| Swiss Knife | `com.swissknife` | werpon2k16/swiss-knife | 多漏洞（hotd0g / worse_query / Airlift 等，beta） |
| Fila | `wiki.qaq.fila` | LinkPass888/Fila | worse_query / hotd0g / blobswap（需 App Group） |
| WQGuard | `com.wqguard.app` | Kianuni/WQGuard | 沙盒越权检测 / IPA 审查（只读） |
| WQToolkit | `com.zhangfuhao.wqtoolkit` | MchinaMd57764/WQToolkit | App Group 容器查询（需 iOS 27+ / App Group） |
| Erosion-CN | `com.jbdotparty.Erosion` | Kianuni/Erosion-CN | worse_query（需 App Group，建议停留 ≤ 27.2.1） |
| 直板也要玻璃 | `com.vct.glassforslabs` | VincentGan260/GlassForSlabs | hotd0g / worse_query |
| HotCards | `cn.naivetomcat.hotcards` | NaiveTomcat/HotCards | hotd0g |
| LaunchShield | `com.sociart.launchshield` | soci-art/LaunchShield | hotd0g / worse_query（四通道） |
| PeakLLM | `com.peakllm.app` | jbjfnb666/PeakLLM | hotd0g / worse_query（端侧 LLM，iOS 27） |
| Drift | `com.sociart.drift` | soci-art/Drift | hotd0g / worse_query（壁纸包） |
| WCDuoGlass | `com.example.wcduoglass` | QQ1828848182/WCDuoGlass-Hotd0g | hotd0g（必须 LiveContainer） |
| RedGlassSwitch | `dev.redglass.switch` | anothermio-pixel/RedGlassSwitch-build-116 | hotd0g / worse_query |
| 聚合助手 | `com.nailongpocket.probe` | iosjs520/JuheAssistant | hotd0g（无需 App Group） |
| WorkTweaks | `cc.forcequit.worse-query` | adnan120hz/WorkTweaks | worse_query（MobileGestalt） |

> 这些 App 都会改系统或其他 App 的私有数据，只装 README 明确支持当前 iOS 版本的；装之前请先看各项目 README。
