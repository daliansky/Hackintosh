## Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理

[![img](https://img.shields.io/github/stars/daliansky/Hackintosh.svg?color=ff69b4&label=%E7%82%B9%E8%B5%9E&logoColor=ff69b4&style=social)](https://github.com/daliansky/Hackintosh) [![img](https://img.shields.io/github/followers/daliansky.svg?label=%E7%B2%89%E4%B8%9D&logoColor=success&style=social)](https://github.com/daliansky/Hackintosh) ![img](https://img.shields.io/github/contributors/daliansky/Hackintosh.svg?color=red&label=%E8%B4%A1%E7%8C%AE%E4%BA%BA%E6%95%B0) [![img](https://img.shields.io/github/last-commit/daliansky/Hackintosh.svg?color=orange&label=%E6%9C%80%E8%BF%91%E6%8F%90%E4%BA%A4)](https://github.com/daliansky/Hackintosh)

## English Version: [Hackintosh long-term maintenance model EFI and installation tutorial](README_en.md)


## 机型讨论：[远景 pcbeta.com](http://bbs.pcbeta.com/viewthread-1795904-1-1.html)

<details>
<summary>更新日志</summary>

更新日期：2027年1月2日

- 新增机型（笔记本）：Dell Latitude 3300、Dell Vostro 16 5630、联想小新 Pad Pro GT 13（TB378FC，ARM 平板）等 3 款
- 补充链接（笔记本）：Lenovo ideapad 330-15IKB、Lenovo Legion 5 15ARH05 / R7000 2020、ASUS ROG 幻16 GU603ZM、Razer Blade Stealth 2018
- 新增驱动 & 工具：ninpia（AMD Phoenix 780M Clean-Room 全栈）、pascal-macos（NVIDIA MX250 无头 Metal）
- 以下为 1月1日 更新
- 新增机型（笔记本）：Acer Chromebook 715、ASUS TUF F15 FX506HC、Lenovo IdeaPad 320 / Yoga Slim 7-13ACN05 / Y7000 2019 / ThinkBook 16p G6 IAX / 小新 14 IAH8、机械革命星耀14 255、HONOR MagicBook Pro 14 2025 等 16 款
- 补充链接（笔记本 / 平板）：Surface Pro 4（Sequoia + AirportMarvell）、Mechrevo S1、小米平板 7 uke（UniXNU 16K 页）、ASRock B450M Pro4、Gigabyte Z390 Gaming X、Yoga Slim 7x（Dell Latitude 7455 移植）等
- 新增台式机：ASUS ROG Ally RC71L 掌机（Tahoe）、尔英 G660I ITX i9-12900HK（Sequoia）
- 以下为 12月31日 更新
- 新增机型（笔记本）：Lenovo ThinkBook 14+ 2025 锐龙版（21VR / Ryzen 7 H 255 / Radeon 780M / Tahoe 26.7.4 / OC 1.0.8）
- 更新驱动：RedNavi 仓库迁移至 rednavi-devs（RDNA3 RX 7800 XT / 7700 XT / 7600 原生显示 + Vulkan + Metal）
- 新增驱动 & 工具：hackperfect（终端诊断：扫描驱动 / USB 端口 / OC 配置，修复隐藏 USB 端口）
<!-- 折叠块只保留最近 3 天，完整历史见下方 Changelog.md -->
<!-- 以下为 12月30日 及更早更新，完整历史见 Changelog.md -->

完整的更新日志：[更新日志](./Changelog.md)

</details>

## 目录
笔记本
- [Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理](#hackintosh-黑苹果长期维护机型-efi-及安装教程整理)
- [English Version: Hackintosh long-term maintenance model EFI and installation tutorial](#english-version-hackintosh-long-term-maintenance-model-efi-and-installation-tutorial)
- [机型讨论：远景 pcbeta.com](#机型讨论远景-pcbetacom)
- [目录](#目录)
- [笔记本部分机型](#笔记本部分机型)
  - [Acer 宏碁](#acer-宏碁)
  - [Asus 华硕](#asus-华硕)
  - [DELL 戴尔](#dell-戴尔)
  - [Gigabyte 技嘉](#gigabyte-技嘉)
  - [Hasee 神舟](#hasee-神舟)
  - [HP 惠普](#hp-惠普)
  - [Huawei 华为](#huawei-华为)
  - [Lenovo 联想](#lenovo-联想)
  - [LG](#lg)
  - [Mechrevo 机械革命](#mechrevo-机械革命)
  - [MSI 微星](#msi-微星)
  - [Razer Blade 雷蛇](#razer-blade-雷蛇)
  - [Samsung 三星](#samsung-三星)
  - [Shinelon 炫龙](#shinelon-炫龙)
  - [Toshiba 东芝](#toshiba-东芝)
  - [XiaoMi 小米](#xiaomi-小米)
  - [Intel 英特尔](#intel-英特尔)
  - [Other 其它](#other-其它)
    - [NVIDIA 机型（笔记本）](#nvidia-机型笔记本)
  - [笔记本更多的机型](#笔记本更多的机型)
  - [笔记本相关资源](#笔记本相关资源)
- [ARM / Android 平板](#arm--android-平板)
- [ARM 单板机](#arm-单板机)
- [台式机](#台式机)
- [AMD Ryzen](#amd-ryzen)
- [INTEL CPU 系列](#intel-cpu-系列)
  - [ASRock 华擎](#asrock-华擎)
  - [ASUS 华硕](#asus-华硕-1)
  - [Dell 戴尔](#dell-戴尔-1)
  - [Gigabyte 技嘉](#gigabyte-技嘉-1)
  - [HP 惠普](#hp-惠普-1)
  - [Intel 英特尔](#intel-英特尔-1)
  - [Lenovo 联想](#lenovo-联想-1)
- [Minisforum 铭凡](#minisforum-铭凡)
  - [MSI 微星](#msi-微星-1)
  - [Mini 迷你系列](#mini-迷你系列)
  - [NVIDIA 机型（台式机）](#nvidia-机型台式机)
  - [台式机其它机型](#台式机其它机型)
- [硬件兼容列表](#硬件兼容列表)
  - [Intel 11-14 代核显 \& AMD Radeon 驱动支持](#intel-11-14-代核显--amd-radeon-驱动支持)
    - [Intel Iris Xe / UHD 770（11th-14th Gen）](#intel-iris-xe--uhd-77011th-14th-gen)
    - [Intel Core Ultra 核显（Meteor Lake / Arrow Lake）](#intel-core-ultra-核显meteor-lake--arrow-lake)
    - [Intel Arc 独立显卡（Xe2 / Battlemage）](#intel-arc-独立显卡xe2--battlemage)
    - [AMD Radeon（全系支持）](#amd-radeon全系支持)
  - [NVIDIA（NullMoth 驱动）](#nvidianullmoth-驱动)
    - [NVIDIA 驱动 \& 工具](#nvidia-驱动--工具)
  - [无线网卡（WiFi）支持列表](#无线网卡wifi支持列表)
    - [博通（Broadcom）](#博通broadcom)
    - [Intel](#intel)
    - [MediaTek](#mediatek)
    - [Realtek](#realtek)
    - [Atheros / Qualcomm](#atheros--qualcomm)
    - [其他](#其他)
    - [选购建议](#选购建议)
- [其它机型请提交到这里](#其它机型请提交到这里)
- [感谢名单](#感谢名单)
- [参考及引用](#参考及引用)
- [QQ 群列表](#qq-群列表)
- [Telegram 群](#telegram-群)
- [微信扫一扫，订阅/直达【黑果小兵的部落阁】](#微信扫一扫订阅直达黑果小兵的部落阁)
- [关于打赏](#关于打赏)
- [项目 Star 数增长趋势](#项目-star-数增长趋势)

## 笔记本部分机型

### Acer 宏碁

| 机型名称                    | 发布地址                                                     | 教程地址                                                     | 备注                                             |
| --------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------ |
| Acer A315-53G               | [链接](https://github.com/hanngoc1406/ACER-A315-53G-Hackintosh-Opencore) |                                                              |                                                  |
| Acer Nitro 5 AN515-46 | [链接](https://github.com/2539421072/AN515-46-macOS-Sequoia-Guide) | | 暗影骑士·龙 2022 / MT7922 / Sequoia |
| Acer Aspire 5741G | [链接](https://github.com/AlexHackintosh/Acer-Aspire-5741G-High-Sierra) | | |
| Acer Aspire VX5-591G | [链接](https://github.com/cleyton1986/Hackintosh-VX5-591G) |  | OpenCore | NVIDIA GTX 1050 |
| Acer Aspire 3 | [链接](https://github.com/Sulaiman3352/Hackintosh_acer3) |  |  |
| Acer aspire v3 | [链接](https://github.com/ValeriiCreates/EFI-for-acer-aspire-v3-772) |  |  |
| Acer Aspire 3 A315-51       | [链接](https://github.com/ZeroInfinityXDA/Acer-A315-51-Hackintosh) |                                                              |                                                  |
| Acer Aspire 3 A315-54K-34P6 | [链接](https://github.com/velickovicdj/A315-54K-34P6_OpenCore_Big_Sur) |                                                              |                                                  |
| Acer Aspire 3 A315-56 | [链接](https://github.com/NaseelNiyas/Acer-a315-56-Opencore) | | |
| Acer Aspire A514-51G        | [链接](https://github.com/yosisetiawan/EFI-Hackintosh-Acer-A514-51G) |                                                              |                                                  |
| Acer Aspire A514-52-37H1    | [链接](https://github.com/samleong123/Acer-Aspire-A514-52-37H1-macOS-Catalina-Clover-EFI) |                                                              |                                                  |
| Acer Aspire A515-51G        | [链接](https://github.com/h-okon/Acer-Aspire-A515-Hackintosh) [链接](https://github.com/AnshulRaghav/Acer-Big-Sur-Hackintosh) |                                                              |                                                  |
| Acer Aspire A515-51G        | [链接](https://github.com/Siddhesh1197/Acer-A515-51G-Hackintosh) | [链接](https://github.com/Siddhesh1197/Acer-A515-51G-Hackintosh/blob/master/README.md) |                                                  |
| Acer Aspire A515-53G-5269 | [链接](https://github.com/TristanListanco/Acer-A515-53G-5269-Opencore-EFI)  |  | |
| Acer Aspire A515-55 | [链接](https://github.com/hanlywijaya/Acer-Aspire-A515-55-Opencore) |  | |
| Acer A515-51G-58VH          |                                                              |                                                              |                                                  |
| Acer A515-52G-58LZ | [链接](https://github.com/tucano3000/ACER-A515-52G-58LZ-HACKINTOSH-OPENCORE) | | |
| Acer A715                   | [链接](https://github.com/WangGang-a1/Acer-A715-EFI)         |                                                              |                                                  |
| Acer Aspire 7 Gaming | [链接](https://github.com/long5436/Ryzentosh-Acer-aspire-7-A715-42G-Opencore-EFI) | | AMD Ryzen 5 5500U |
| Acer Aspire 7 A715-75G-50SA | [链接](https://github.com/AbhaySingh15/Acer-aspire-7-A715-75G-Opencore-EFI) | | |
| Acer Aspire 7 A715-75G-50TA | [链接](https://github.com/ambujs89/acer-aspire-7-A715-75G-50TA-Opencore-EFI)                                                                                                                                     |                                                                                      |                                            |
| Acer Aspire E1-471G         | [链接](https://github.com/matthew728960/Clover-ACER-E1-471G) | [链接](https://github.com/matthew728960/Clover-ACER-E1-471G/blob/master/README.md) | ACER Aspire E1-471g                              |
| Acer Aspire E5-471G         | [链接](https://github.com/THLIVSQAZ/ACER-E5-471G-OpenCore) [链接](https://github.com/THLIVSQAZ/ACER-E5-471G-Clover) |                                                              |                                                  |
| Acer Aspire E5 475G         | [链接](https://github.com/hilmanshini/Acer-Aspire-E5-475G-Clover-Hackintosh) |                                                              |                                                  |
| Acer Aspire E5-476G         | [链接](https://github.com/budhilaw/Acer-E5-476G-Hackintosh) [链接](https://github.com/rockavoldy/Acer-E5-476G-Hackintosh)<br />[链接](https://github.com/temamumtaza/Hackintosh-Catalina-Acer-e5-476g) |                                                              | 链接 1 = i5-8250U; 链接 2 = i3-6006U（OpenCore） |
| Acer Aspire E5-571-5552     | [链接](https://github.com/GaryDoooo/acer_e51_osx)            |                                                              |                                                  |
| Acer Aspire E5-571G         | [链接](https://github.com/daviiid99/Acer-Aspire-E5-571G)     |                                                              |                                                  |
| Acer Aspire E1-571G         | [链接](https://github.com/DiogoSilva48/Acer-E1-571G-Hackintosh) |                                                              |                                                  |
| Acer Aspire E1-572G         | [链接](https://github.com/TonyStark10006/Acer_E1-572G_Hackintosh_EFI) |                                                              |                                                  |
| Acer Aspire E5-575G         | [链接](https://github.com/Davone98/Hackintosh-Acer-Aspire-E5-575G) |                                                              |                                                  |
| Acer Aspire E5-575G-53vg    | [链接](https://github.com/RabinPhaiju/acer-aspire-e5-575g-53vg-EFI)                                                                                                                                              |                                                                                      |                                            |
| Acer Aspire E5-575 | [链接](https://github.com/nishansalian/acer-aspire-e5-575-hackintosh-efi) | | i3-6100U / Skylake / Monterey ~ Tahoe / WiFi 需自换网卡 |
| Acer Aspire P3-171 | [链接](https://github.com/youheng7185/aspire-p3-171-opencore-efi) | | |
| Acer Aspire V 15 V5-591G    | [链接](https://github.com/kushwavez/acer-aspire-v5-591g-clover-efi) |                                                              |                                                  |
| Acer Aspire V3-371 | [链接](https://github.com/WhosPix3l/Aspire-V3-EFI) | | |
| Acer Aspire VN7-591G        | [链接](https://github.com/zhangyan56/acer-vn7-591G-i5-4210H-macos-10.15.5-EFI) |                                                              |                                                  |
| Acer ES1-572-37pz           | [链接](https://github.com/joodrew/hackintosh-acer-es1-572-37pz) |                                                              |                                                  |
| Acer F5-573G                |                                                              |                                                              |                                                  |
| Acer F5-573G-55PJ           |                                                              |                                                              |                                                  |
| Acer F5-573g-75A3           | [链接](https://github.com/vinicioslc/HACKINTOSH-ACER-F5-573G-75A3) |                                                              |                                                  |
| Acer Nitro 5 AN515-44-R99Q | [链接](https://github.com/myusernameisvista/Acer-Nitro-5-AN515-44-Ryzentosh-EFI) | | AMD Ryzen 5 4600H |
| Acer Nitro V15 (RTX 4050) | [链接](https://github.com/ravaloot/Acer-Nitro-V15-Hackintosh) [链接](https://github.com/sasiskax41/nitro-v15-rtx4050-hackintosh) | | RTX 4050 + NullMoth 2.5.4 Metal / AMD Ryzen |
| Acer Nitro V15 ANV15-41-R2M0 | [链接](https://github.com/nftcworks/Acer-Nitro-V15-Ryzen-7535HS-Radeon660M) | | Ryzen 5 7535HS / Radeon 660M Metal 3（Radeonized 0.1.1）/ RTX 2050 默认 SSDT-dGPU-Off 关闭（可选 NullMoth 2.8.1 + PrimeBridge 0.7.1 Metal 4）/ MT7921 / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,2 |
| Acer Nitro 5 AN515-50U2     | [链接](https://github.com/Lojhan/EFI-ASPIRE-5-NITRO-AN515-50U2) |                                                              |                                                  |
| Acer Nitro 5 AN515-52       | [链接](https://github.com/tien191web/Acer-Nitro5-AN515-52-EFIhackintosh) |                                                              |                                                  |
| Acer Nitro 5 AN515-52-593F | [链接](https://github.com/ezyway/EFI-AN515-52-593F) | | |
| Acer Nitro 5 AN515-54       | [链接](https://github.com/jigarpatel7600/Acer-Nitro5)        |                                                              |                                                  |
| Acer Nitro 5 AN515-54-51NJ | [链接](https://github.com/MKC-MKC/Acer_Nitro_5_AN515-54-51NJ-EFI-OpenCore) | | |
| Acer Nitro 5-an515-54-58CL  | [链接](https://github.com/YuryRegis/Acer-Nitro5-AN515-54-58CL) |                                                              |                                                  |
| Acer Nitro 5 AN515-56 | [链接](https://github.com/Kleo08s/AN515-56-OC) | | i7-11370H / Iris Xe + GTX 1650 Mobile（独显未验证）/ 16GB / 15.6" FHD 144Hz / OC 0.8.7 / Tahoe 26.7 |
| Acer Nitro 5 AN515-57 | [链接](https://github.com/doctor0403/hackintosh-acer-nitro-an515-57-opencore) | | i7-11800H（Tiger Lake-H45）/ UHD 0x9A60 走 WhateverXe 0.8.7（-wegnoegpu -wex-skip-gputicks -wex-tgl-edp-keep）/ RTX 3050 Ti 10DE:25A0 屏蔽 / Killer AX1650i 走 ForbiddenItlwm / ALC295 layout 13 / USBToolBox UTBMap / OC / Tahoe 26（25G429）/ MacBookPro16,2 |
| Acer nitro 5 an517-51       | [链接](https://github.com/SaeedHaidar/Nitro-5-an517-51-Hackintosh) |                                                              |                                                  |
| Acer Nitro 5 an517-51-55NT | [链接](https://github.com/sostenesg7/Nitro5-an517-51-55NT-hackintosh-EFI) | | |
| Acer Predator Helios 300    | [链接](https://github.com/PruvostMaxime/Hackintosh-Predator-300) [链接](https://github.com/KadeReolance/Predator-Helios-300-OpenCore-0.6.2)<br />[链接](https://github.com/suryavamsi6/EFI_Acer_Predator_Helios_300) |                                                              |                                                  |
| Acer Predator G3-571        | [链接](https://github.com/geminis3/Predator-G3-571-OC)       |                                                              |                                                  |
| Acer Predator Triton 500 (PT515-51) | [链接](https://github.com/rojandotpro/PT515-51-Hackintosh) | | Tahoe + PredatorSense 自定义应用 |
| Acer Swift 3                | [链接](https://github.com/FallenChromium/Acer-Swift3-2018-hackintosh) |                                                              | SF315-51-518S                                    |
| Acer Swift 3 52G            | [链接](https://github.com/geekcjj/Clover-Acer-Swift3-SF315-52G) |                                                              | Acer-Swift3-SF315-52G                            |
| Acer Swift 3 SF314-54       | [链接](https://github.com/diepeterpan/Acer-Swift-3-SF314-54-2018-MacOS-Big-Sur) |                                                              |                                                  |
| Acer Swift 3 SF314-56 | [链接](https://github.com/mahmutburaktansu/Acer-Swift-3-SF314-56-Hackintosh-EFI) | | Sequoia 15.8.1 / OC 1.0.8 / MacBookPro15,2 |
| Acer Aspire E5-523 | [链接](https://github.com/Lost-Entrepreneur439/aspire-e5-523-hackintosh) | | Ventura 13 / OC / MacBookPro14,1 |
| Acer Swift 3 SF314-55G      | [链接](https://github.com/cjtim/SF314-55G-hackintosh) [链接](https://github.com/cjtim/SF314-55G-hackintosh) |                                                              | Acer Swift 3 2019 SF314-55G                      |
| Acer Swift 5                | [链接](https://github.com/ghayyem/acer_swift_5_1065g7)       |                                                              | i7-1065G7                                        |
| Acer Veriton D430 Gen4/6    | [链接](https://github.com/SummerEmber/ACER-Veriton-D430-Gen4) [链接](https://github.com/SummerEmber/ACER-Veriton-D430-Gen6) |                                                              |                                                  |
| Acer V3-471G                | [链接](https://github.com/oneveb/Acer-V3-471G)               |                                                              |                                                  |
| Acer V3-572G-51MR           | [链接](https://github.com/AnoldmanLiSir/Acer-V3-572G-51MR)   | [链接](https://github.com/AnoldmanLiSir/Acer-V3-572G-51MR/blob/master/README.md) |                                                  |
| Acer V5-572                 | [链接](https://github.com/7ack/Acer-V5-572-Hackintosh)       | [链接](https://github.com/7ack/Acer-V5-572-Hackintosh/blob/master/readme.md) |                                                  |
| Acer Aspire V5-573P         | [链接](https://github.com/xtrs84zk/Aspire-V5-573P-Hackintosh) |                                                              |                                                  |
| Acer VN7-793g               | [链接](https://github.com/cedric-bour/Acer-VN7-793g-Hackintosh) |                                                              |                                                  |
| Acer-K50-10-525V            | [链接](https://github.com/mingslife/Acer-K50-10-525V-Hackintosh) |                                                              |                                                  |
| Acer VX5-591G           | [链接](https://github.com/Chakid/Acer-VX15-Hackintosh)       |                                                              |            宏碁暗影骑士3                |
| Acer TravelMate P246-MG | [链接](https://github.com/sebasrock156/Acer-TravelMate-P246-MG-OpenCore) | | |
| Acer Travelmate P248     | [链接](https://github.com/jamesciq/Acer-Travelmate-P248-hackintosh-EFI) |                                                           |                             |
| Acer TravelMate TX520-G2-MG | [链接](https://github.com/zqlovezone/ACER-TX520-Hackintosh-Opencore) |                                                              |                                                  |
| Acer P258-MG                | [链接](https://github.com/lgs3137/ACER_P258_MG-macOS)        |                                                              |    |
| Acer A315-55G	|[链接](https://github.com/tkkinn/opencore-a315-55g)	|		|		|
| Acer Aspire VX15	|[链接](https://github.com/dongcodebmt/VX5-591G-OpenCore)	|		|		|
| Acer Swift 5 SF514-53T | [链接](https://github.com/loktoto/Acer-Mac-EFI) |  | i7-8565U / UHD 620 / AC 9560 / Sequoia 15.8.3 / OC 1.0.9 |
| Acer Chromebook 715 (CB715-1W) | [链接](https://github.com/tankoki/Acer-Chromebook715-Hackintosh) | | i5-8250U / UHD 620 / MrChromebox coreboot / KblAVSAudio / Sequoia 15.8.5 |
| Acer Aspire Lite AL15-41 | [链接](https://github.com/777abhishek/acer-al15-41-hackintosh) | | Ryzen 7 5700U / Radeon / NootedRed 0.9.0 / RTL8851BE / Tahoe 26.7.5（睡眠、iMessage 不可靠） |
| Acer Aspire 8730G (2008) | [链接](https://github.com/SlightlySuperior94/Acer-Aspire-8730G-Legacy-Hackintosh) | | 18.4" 2008 老平台 / OpenCore + 自研驱动 Legacy 黑苹果 |
| Acer Aspire 5920G (2007) | [链接](https://github.com/SlightlySuperior94/Acer-Aspire-5920G-Legacy-Hackintosh) | | 2007 老平台 / Mac OS X 10.4 Tiger → macOS 26 Tahoe |
| Acer Nitro V15 ANV15-51 | [链接](https://github.com/LucasRibeiro36/acer-nitro-anv15-51-hackintosh) | | Intel UHD（WhateverXe）+ RTX 3050（nullmoth 3.4.1）混合 / Sequoia 15.8.4 / 自研 kext |
| Hackintosh | [链接](https://github.com/daliansky/Hackintosh) |  |  |

### Asus 华硕

| 机型名称                          | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| --------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| ASRock B560M | [链接](https://github.com/QuanTrieuPCYT/ASRock-B560M-Pro4_Hackintosh) |  | OpenCore | i9-11900F | AMD Radeon RX 6600 |
| Asus A43SJ                        | [链接](https://github.com/badruzeus/Hackintosh-Asus-A43SJ)   | [链接](https://github.com/badruzeus/Hackintosh-Asus-A43SJ/blob/master/README.md) | Asus A43SJ                                                   |
| Asus A411UF                       | [链接](https://github.com/faizauthar12/Asus_A411UF_Hackintosh) |                                                              |                                                              |
| Asus A441-A456 | [链接](https://github.com/DanteHub/hackintool-oc-ASUAA441-A456) | | |
| Asus A442UF                       | [链接](https://github.com/ryansat/Hackintosh-A442UF)         |                                                              |                                                              |
| Asus A442URR                      |                                                              |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Asus A455LA                       | [链接](https://github.com/Semutbanyak/Semutbanyak-Asus-A455LA-WX668D-hackintosh-OpenCore) |                                                              | Asus S455LA                                                  |
| Asus A455LF-WX039D Series         | [链接](https://github.com/asepms92/Hackintosh-Asus-A455LF-Notebook) |                                                              |                                                              |
| Asus A456UF(X456UF)               |                                                              |                                                              |                                                              |
| Asus A550JK4200                   | [链接](https://github.com/hehuapei/ASUS-a550jk-4200---macOS) |                                                              |                                                              |
| Asus F455LD                       | [链接](https://github.com/athlonreg/Asus-F455LD-i5-4210u)    |                                                              |                                                              |
| Asus FL5900U                      | [链接](https://github.com/rjm521/asus-fl5900u-hackintosh-oc) |                                                              |                                                              |
| Asus FX55VD DM001D | [链接](https://github.com/fikriardyant/ASUS-fx553vd-dm001d-hackintosh-OC) | | |
| Asus FX504GE-ES72                 | [链接](https://github.com/MegaStood/Hackintosh-FX504GE-ES72) |                                                              |                                                              |
| Asus FX505GD                      | [链接](https://github.com/kreactnative/hackintosh-mojave-fx505gd) |                                                              | ASUS TUF GAMING FX505GD-BQ071T                               |
| Asus FX505GT | [链接](https://github.com/XIONGBAB/ASUS_FX505_EFI) | |  |
| Asus F556U (X556UQK)              | [链接](https://github.com/systemfaliure/Asus-X556UQK-hackintosh#Asus-f556u-x556uqk---high-sierra-hackintosh) | [链接](https://github.com/systemfaliure/Asus-X556UQK-hackintosh/blob/master/README.md) | Asus F556U (X556UQK)                                         |
| Asus FX50J                        | [链接](https://github.com/Xc2333/Hackintosh-Asus-FX50J)      |                                                              |                                                              |
| Asus FX50V                        | [链接](https://github.com/Cyberhan123/Hackintosh-ASUS--FX50V) |                                                              |                                                              |
| Asus FX86FE（FX505GE）                 | [链接](https://github.com/EricCui2333/FX86FE-OpenCore-0.5.5) |                                                              |                                                              |
| Asus FX533VD                      |                                                              |                                                              |                                                              |
| Asus GL503GE                      | [链接](https://github.com/Bimoaryo5/ASUS-GL503GE-Hackintosh-master) |                                                              |                                                              |
| Asus FX86FE（飞行堡垒 6）         | [链接](https://github.com/MEMUZE-Hackintosh/ASUS-FX86FE-OC) [链接](https://github.com/1260839205/FX86FE-OC-EFI) |                                                              |                                                              |
| Asus GL551JW                      | [链接](https://github.com/zacharyrs/GL551JW-Hackintosh)      |                                                              |                                                              |
| Asus GL552VW                      | [链接](https://github.com/originman521/Hackintosh-ASUS-FXPRO-GL552VW) [链接](https://github.com/Armageddon95/ASUS-GL552VW-OC-EFI) |                                                              | 飞行堡垒 2016 FXPRO                                          |
| Asus G60VW                        |                                                              |                                                              |                                                              |
| Asus K501LB                       | [链接](https://github.com/ApolloRisky/EFI_Clover-Asus-K501LB-Mojave) |                                                              |                                                              |
| Asus K550J | [链接](https://github.com/BrandTime/Asus-K550J-Hackintosh) | | |
| Asus K555UB Series                | [链接](https://github.com/sutsurup/ASUS-K555UB-Hackintosh)   | [链接](https://github.com/sutsurup/ASUS-K555UB-Hackintosh/blob/master/README.md) | XO092T - XO093T - XO096T - XO097T<br />XO066T - XO198T - XO266T - XO099D - XO227D |
| Asus K55VD                        | [链接](https://github.com/southernvevo/Asus-K55VD-HACKINTOSH) | [链接](https://github.com/southernvevo/Asus-K55VD-HACKINTOSH/blob/master/README.md) | Asus K55VD                                                   |
| Asus K555LD                       | [链接](https://github.com/kongbg/asus-k555ld-4210U)          | [链接](https://github.com/kongbg/asus-k555ld-4210U/blob/master/README.md) | Asus K555LD                                                  |
| Asus VivoBook M413IA | [链接](https://github.com/AppleOSX/M413IA) |  | R5-4500U |
| Asus VivoBook FL8700JP (X509JP) | [链接](https://github.com/bilijp153/ASUS-VivoBook-FL8700JP-X509JP--icelake-i7-1065G7-Hackintosh) | | i7-1065G7 / Ice Lake |
| Asus N550JK                       | [链接](https://github.com/AlirezaTheH/asus-n550jk-hackintosh) |                                                              |                                                              |
| Asus N550JV                       | [链接](https://github.com/bakedpotato191/asusn550jv-hackintosh) |                                                              |                                                              |
| Asus N551JK                       | [链接](https://github.com/basett1/Asus-N551JK-OC-EFI)        |                                                              |                                                              |
| Asus Laptop N56VZ                 | [链接](https://github.com/signxer/N56VZ-Hackintosh)          |                                                              |                                                              |
| Asus P8P67 PRO                    | [链接](https://github.com/rafaelmaeuer/Asus-P8P67Pro-Hackintosh) | [链接](https://github.com/rafaelmaeuer/Asus-P8P67Pro-Hackintosh/blob/master/readme.md) |                                                              |
| Asus R414U                        |                                                              | [链接](https://github.com/LHB6540/Asus-R414-Hackintosh-10.15.4) | 10.13&10.15                                                  |
| Asus ROG GL502VSK                 | [链接](https://github.com/bursonz/ASUS-ROG-Strix-S5-GL502VSK-Hackintosh) |                                                              |                                                              |
| Asus ROG Strix G15 G512LU         | [链接](https://github.com/MahdiBM/OpenCoreHackintoshEFI)     |                                                              |                                                              |
| Asus ROG Strix G15 - G512LV       | [链接](https://github.com/ehinium/Asus-ROG-Strix-G15-G512LV-OpenCore) |                                                              | i7 10750H                                                    |
| Asus ROG GL552JX                  | [链接](https://github.com/javanesse/Asus-ROG-GL552JX-High-Sierra-10.13-Hackintosh) |                                                              | Asus ROG GL552JX                                             |
| Asus ROG GL552VX                  | [链接](https://github.com/xuanquydsr/Gl552VX-Mojave) [链接](https://github.com/ifuncoding/EFI-OC-ROG-gl552vx) |                                                              |                                                              |
| Asus ROG GL553VD                  | [链接](https://github.com/MohammadtaghiFarkhondekar/macOS-Mojave-For-Asus-ROG-GL553VD) |                                                              |                                                              |
| Asus ROG Strix Hero II GL504GM    | [链接](https://github.com/664235822/EFI-OpenCore)            |                                                              | 华硕玩家国度 ROG 魔霸 2                                      |
| Asus ROG X13 Flow | [链接](https://github.com/zabdottler/ROG-X13-Flow-hackintosh) | | 华硕幻 13 AMD Ryzen 9 5900HS |
| Asus ROG Zephyrus M GM501GS       | [链接](https://github.com/kylergib/Asus-Zephyrus-M-gm501gs-Mojave) |                                                              |                                                              |
| Asus ROG Zephyrus M15 GU502LW     | [链接](https://github.com/RmondJone/ROG-Zephyrus-M15-Hackintosh-GU502LW) |                                                              | 华硕玩家国度幻15                                             |
| Asus ROG Zephyrus S GX531GS       |                                                              |                                                              | 华硕玩家国度冰刃 3                                           |
| Asus ROG-Zephyrus-G14-GA401(2020-2021) | [链接](https://github.com/PIut02/ROG-Zephyrus-G14-GA401-Hackintosh) | | 华硕幻14<br />AMD Ryzen 7 4800HS/5800HS |
| Asus ROG Zephyrus G14 2022 (GA402RJ) | [链接](https://github.com/ttpro7/ZephyrusG14-2022-Hackintosh) | | i7-12700H + RTX 3060 / Tahoe 26.7.1 / Parallels |
| Asus ROG Zephyrus G14 2021 (GA401QM) | [链接](https://github.com/abelendeshaw/Hackintosh-EFI) | | Ryzen 7 5800HS + RTX 3060 / Tahoe 排障指南 |
| ASUS ROG Strix G713PV | [链接](https://github.com/Tao0803nji/Asus-ROG-Strix-G713PV-Hackintosh) | | Ryzen 9 7845HX + RTX 4060 / macOS 26 |
| Asus ZenBook 13 OLED UX325EA | [链接](https://github.com/AS2812/ZenBook-UX325EA-Hackintosh) | | i7-1165G7 / Sonoma + 修复黑屏的 WhateverXe |
| Asus ROG GL703ge                  |                                                              |                                                              |                                                              |
| ASUS ROG GL753VD | [链接](https://github.com/namxg6626/Asus-GL753VD-hackintosh-opencore) | | |
| Asus ROG Strix G17 G712LW | [链接](https://github.com/tueminh192/Asus-g712lw-prebuilt-efi) | | |
| Asus ROG GX701                    | [链接](https://github.com/laeo/hackintosh-rog-gx701-efi)     |                                                              |                                                              |
| Asus S4000VA                      | [链接](https://github.com/stonexing/Asus-S4000VA8550-Hackintosh) |                                                              | 华硕灵耀 i7-8550U                                            |
| Asus S4100V                       | [链接](https://github.com/loong1992/Asus_S4100VN8250U_Hackintosh) |                                                              |                                                              |
| Asus S510UQ                       | [链接](https://github.com/KINGKONG2808/Hackintosh_ASUSS510UQ) [链接](https://github.com/JoK3rLeE/Asus-S510UQ-BQ178T) |                                                              | Asus VivoBook S150UQ-BQ178T                                  |
| Asus S5300FN                      | [链接](https://github.com/Jie2GG/Hackintosh-ASUS-S5300FN)    |                                                              | 华硕灵耀 2 代                                                |
| Asus S530UN                       | [链接](https://github.com/tunglamvghy/AsusS530UN-hackintosh) |                                                              |                                                              |
| Asus TP300LD                      | [链接](https://github.com/danang-id/ASUS-TP300LD-ESP)        |                                                              |                                                              |
| Asus TP412FA | [链接](https://github.com/danang-id/ASUS-TP412FA-ESP) | | |
| Asus TUF Gaming FX504             | [链接](https://github.com/PoomSmart/Asus-FX504GE-Hackintosh) [链接](https://github.com/angeljavan/AUSU-FX80GE-FX504Ge-efi) | [链接](https://github.com/PoomSmart/Asus-FX504GE-Hackintosh/blob/master/README.md) | 华硕 FX80GE FX504GE                                          |
| Asus TUF FX504 (GE/GD/GM) | [链接](https://github.com/aelbassuony/ASUS-TUF-FX504-Hackintosh) | | i7-8750H / UHD 630 / macOS Tahoe / OC 1.0.8 |
| Asus ROG Flow X13 (2023) | [链接](https://github.com/DrLinjiu/ROG-Flow-X13-2023-Hackintosh) | | AMD Ryzen / macOS Sequoia+Tahoe / 双模触控 / OCAT 手动调整 |
| Asus TUF 505GE                    | [链接](https://github.com/SonHai32/TUF_505GE_EFI_OC_0.6.6_SP_BigSur) |                                                              |                                                              |
| Asus TUF 15 FX506L                | [链接](https://github.com/VGerris/asus-tuf-15-opencore)      |                                                              |                                                              |
| Asus TUF F15 (FX506LHB) | [链接](https://github.com/burakceyy/ASUS-TUF-F15-FX506LHB-macOS-Tahoe-EFI) | | i5-10300H / UHD 630 / AX210 / macOS Tahoe |
| Asus TUF F15 (FX507ZC4) | [链接](https://github.com/Anakagung24/efi-hackintosh-asus-tuf-f15-fx507zc4) [链接](https://github.com/rty-ann/asusfx507zc4hackintosh) | | i7-12700H / WhateverXe Metal 2 / Sequoia / OC 1.0.9<br />rty-ann 版：Sequoia 15.8.3 / OC 1.0.8 DEBUG / Iris Xe 80EU @144Hz Metal 2 |
| Asus UX32VD | [链接](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh) | | |
| Asus UX461UA                      | [链接](https://github.com/UdaraWanasinghe/Asus-UX461UA-OpenCore-EFI) |                                                              |                                                              |
| Asus UX501JW                      | [链接](https://github.com/firefly917/Hackintosh_Asus-UX501JW_Mojave) |                                                              |                                                              |
| Asus VivoBook 15 X510UQ / S5100UQ | [链接](https://github.com/wishayne/hackintosh-Asus-S5100UQ-X510UQ) |                                                              |                                                              |
| Asus Vivobook S13 S330FN          | [链接](https://github.com/deniro98/s330fn)                   |                                                              |                                                              |
| Asus X441U                        | [链接](https://github.com/Bach0409/EFI-Asusx441u)            |                                                              | 华硕 adol I330FN                                             |
| Asus X441UA-GA348T | [链接](https://github.com/nu99etz/ASUS-X441UA-GA348T-Hackintosh-EFI-OpenCore) | |  |
| Asus X441UB                       |                                                              |                                                              |                                                              |
| Asus X411UF | [链接](https://github.com/itsluquis/ASUS-S14-X411-OpenCore) | | |
| Asus X441UV                       | [链接](https://github.com/MinorityCode/asus-x441uv-hackintosh-files) |                                                              |                                                              |
| Asus VivoBook A412F | [链接](https://github.com/lay870/EFI-OC-Monterey-ASUS-VivoBook-A412F) [链接](https://github.com/Galaxon2710/ASUS-VivoBook-A412FA-Hackintosh-Sonoma) | | |
| Asus A442URR                      |                                                              |                                                              |                                                              |
| Asus VivoBook FL8000u             | [链接](https://github.com/jacid233/hackintosh-for-fl8000u)   |                                                              |                                                              |
| Asus VivoBook FL8000UQ            | [链接](https://github.com/alexanderkin/ASUS-FL8000UQ-Hackintosh/releases) | [链接](https://github.com/alexanderkin/ASUS-FL8000UQ-Hackintosh) | ASUS FL8000UQ i7-8550U GeForce 940MX                         |
| ASUS VivoBook FL8700JP            | [链接](https://github.com/bilijp153/ASUS-VivoBook-FL8700JP-Hackintosh) |                                                              |                                                              |
| Asus VivoBook Max X441UVK         | [链接](https://alfinauzikri.github.io/Asus-Vivobook-Max-X441UVK-Hackintosh/) |                                                              |                                                              |
| Asus VivoBook K15 OLED (K513EA) | [链接](https://github.com/Kaushal-snap/ASUS-VivoBook-K15-OLED-Hackintosh) | | i5-1135G7 / Iris Xe / Tahoe 26.7.1 |
| ASUS Vivobook S15 S5507QA (Snapdragon) | [链接](https://github.com/adamikoo/snapdragon-hackintosh-asus-vm) | | Snapdragon ARM64 / QEMU 双系统实验 |
| ASUS Vivobook Pro 15 N580GD | [链接](https://github.com/Iwantwater1116/EFI_Hackintosh_ASUS_VivoBook_Pro_15_N580GD_OC7.3) | | |
| ASUS VivoBook Max X441U (X441UA/UV/UR) | [链接](https://github.com/imam-muwatok/opencore-asus-x441u-started) | | i3-6006U / HD 520 / 920MX 屏蔽 / macOS（OpenCore） |
| Asus VivoBook S15 S510UA          | [链接](https://github.com/tctien342/Asus-Vivobook-S510UA-High-Sierra-10.13-Hackintosh) | [链接](https://github.com/tctien342/Asus-Vivobook-S510UA-High-Sierra-10.13-Hackintosh/blob/master/README.md) | Vivobook S510UA                                              |
| Asus Vivobook S530UA BQ100T       | [链接](https://github.com/superzeldalink/Asus-Vivobook-S530-hackintosh) |                                                              |                                                              |
| Asus Vivobook S510UNR - BQ114     | [链接](https://github.com/dayfly/Asus-S510UN-EFI)            |                                                              |                                                              |
| Asus VivoBook S510UQ-BQ178T       | [链接](https://github.com/JoK3rLeE/Asus-S510UQ-BQ178T)       |                                                              |                                                              |
| Asus VivoBook X510UQR             | [链接](https://github.com/nguyentrucxinh/Asus-VivoBook-X510UQR-Hackintosh) | [链接](https://github.com/nguyentrucxinh/Asus-VivoBook-X510UQR-Hackintosh/blob/master/README.md) |                                                              |
| Asus VivoBook X509FA              | [链接](https://github.com/chuquoctuan2704/Asus_vivobook_X509FA_EFI_OC) |                                                              |                                                              |
| Asus VivoBook X509FB              | [链接](https://github.com/Miracle-Sakuno/Asus-VivoBook-X509FB-Hackintosh) |                                                              |                                                              |
| Asus Vivobook X515JA | [链接](https://github.com/Bhavinjain260/Asus-Vivobook15-X515JA-Opencore) | | |
| Asus VivoBook Y5000U (X507UBR)    | [链接](https://github.com/lgs3137/ASUS_Y5000U_X507UBR-macOS) |                                                              |                                                              |
| Asus W419LD                       | [链接](https://github.com/Yasin27878/Hackintosh-ASUS-W419LD) |                                                              |                                                              |
| Asus X45C                         | [链接](https://github.com/ipang-dwi/efi-high-sierra)         |                                                              |                                                              |
| Asus X450JB                       | [链接](https://github.com/xiaoMGitHub/Asus_X450JB_Hackintosh) |                                                              |                                                              |
| Asus X455LA                       | [链接](https://github.com/FajarBaiz/X455LA-EFI-HACKINTOSH)   |                                                              |                                                              |
| Asus X455LJ                       | [链接](https://github.com/umarhadi/asus-x455lj-mojave)       |                                                              |                                                              |
| Asus X540LJ                       | [链接](https://github.com/shammu2bd/Asus-X540LJ-Hackintosh-OpenCore) |                                                              |                                                              |
| Asus X542u                        | [链接](https://github.com/nguyencuongit96/efi-asus-x542-hackintosh) |                                                              |                                                              |
| Asus X542UN                       | [链接](https://github.com/yCatDev/asus_x542un-hackintosh)    |                                                              |                                                              |
| Asus X550JX                       | [链接](https://github.com/gaoliang/Asus-X550JX-Hackintosh)   |                                                              |                                                              |
| Asus X550VQ                      | [链接](https://github.com/engsr6982/ASUS-X550VQ-Hackintosh) |                                                              |                                                              |
| Asus X550VX                       | [链接](https://github.com/lramadhan/hackintosh-asus-x550vx)  |                                                              |                                                              |
| Asus X550VXK                      | [链接](https://github.com/Giovix92/efi_x550vxk)              |                                                              |                                                              |
| Asus X555LB                       | [链接](https://github.com/emre1393/Asus-x555lb-mojave-efi)   |                                                              |                                                              |
| Asus X555UA                       | [链接](https://github.com/trinhdvt/OpenCore-EFI)             |                                                              |                                                              |
| Asus X555UQ                       | [链接](https://github.com/loyio/Asus-X555UQ-hackintosh)      |                                                              | 网卡使用博通 BCM94360HMB,OC 支持 Big Sur                     |
| Asus X556UAK                      | [链接](https://github.com/sumukshashidhar/asus-x556-uak-efi-configuration) |                                                              |                                                              |
| Asus X556UJ                       | [链接](https://github.com/milanista18/ASUSX556UJ)            |                                                              |                                                              |
| Asus X556UQ                       | [链接](https://github.com/IlhamSevensky/ASUS-X556UQ-HACKINTOSH) |                                                              | A556U                                                        |
| Asus X556UV                       | [链接](https://github.com/Amview/ASUS-X556UV-Hackintosh)     |                                                              |                                                              |
| Asus X75VC-TY056D                 | [链接](https://github.com/Jesterjke/ASUS-X75VC-Hackintosh)   |                                                              |                                                              |
| Asus X751LJ                       |                                                              |                                                              |                                                              |
| Asus ZenBook 系列                 | [链接](https://github.com/hieplpvip/Asus-ZENBOOK-HACKINTOSH) | [链接](https://www.tonymacx86.com/threads/guide-Asus-zenbook-using-clover-uefi-hotpatch.257448/) | 支持型号: UX310 - UX330 - UX330<br />UX410 - UX430 - UX430   |
| Asus ZenBook Flip UX360UAK        | [链接](https://github.com/Frizz925/UX360UAK-Hackintosh)      | [链接](https://github.com/Frizz925/UX360UAK-Hackintosh/blob/master/README.md) |                                                              |
| Asus ZenBook UX32VD               | [链接](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh) | [链接](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh/blob/master/readme.md) | Asus UX32VD                                                  |
| Asus ZenBook UX305FA              | [链接](https://github.com/nganhquoc95/clover-ux305fa) [链接](https://github.com/lehoa1806/UX305FA-OpenCore) |                                                              |                                                              |
| Asus ZenBook UX305UA              | [链接](https://github.com/aryamawb/asus-ux305ua-hackintosh)  |                                                              |                                                              |
| Asus ZenBook UX330UAK             | [链接](https://github.com/Rybo713/UX330UA-macOS)             | [链接](https://github.com/Rybo713/UX330UA-macOS/blob/master/README.md) | Asus UX330UAK (Kabylake）                                    |
| Asus Zenbook UX331                | [链接](https://github.com/VortexisTV/Asus-Zenbook-UX331-Hackintosh) |                                                              |                                                              |
| Asus Zenbook UX433FN              | [链接](https://github.com/letanga/UX433FN-OpenCore-EFI)      |                                                              |                                                              |
| Asus Zenbook UX450FDX             | [链接](https://github.com/xvAcid/Hackintosh_Zenbook_UX450FDX) |                                                              |                                                              |
| ASUS Zenbook UM3402YA | [链接](https://github.com/redhevil/ASUS-UM3402YA-Hackintosh) | | Ryzen 7 5825U / Vega 8 / Sequoia / MT7922 |
| Asus Zenbook UX463F | [链接](https://github.com/MSzturc/ASUS-Zenbook-Flip-UX463-OpenCore) | | |
| Asus Zenbook 3 UX490              | [链接](https://github.com/VillenaDeveloper/asus-ux490-hackintosh) |                                                              |                                                              |
| STRIX B550 | [链接](https://github.com/Emanuele-Chiummo/hackintosh-b550f-ryzen7-rx6900xt) |  | OpenCore | ryzen7 | AMD Radeon rx6900 |
| PRIME Z390 | [链接](https://github.com/petrouv/Hackintosh-ASUS-PRIME-Z390-A-i3-8350K-UHD630) |  | OpenCore | i3-8350K |
| PRIME Z370 | [链接](https://github.com/ratan-ops/EFI) |  | OpenCore | i7-9700F | Intel UHD Graphics |
| Tahoe-OC Asus-TUF-A15-FA506IHRB | [链接](https://github.com/MiskaWasTaken/Tahoe-OC-EFI-Asus-TUF-A15-FA506IHRB) |  | OpenCore | Ryzen 5 4600H | NVIDIA GTX 1650 |
| PRIME H310M | [链接](https://github.com/tuananh511/EFI-ASUS-PRIME-H310M-E-R2.0) |  | OpenCore | i3-9100F | NVIDIA GTX 1060 |
| Asus-K53SC | [链接](https://github.com/MIAMIcooler/Asus-K53SC-OpenCore) |  | OpenCore |
| Asus-Zenbook13 | [链接](https://github.com/brodsbytes/Asus-Zenbook13-Hackintosh-EFI) |  | OpenCore |
| ASUS-TUF-FX504GE | [链接](https://github.com/Sanqing678/ASUS-TUF-FX504GE-Hackintosh) [链接](https://github.com/yisonsam/FX504GE-Tahoe-Hackintosh) |  | OpenCore | i7-8750H | Intel UHD Graphics |
| ASUS-TUF-GAMING-FX506LH | [链接](https://github.com/vinzelato/ASUS-TUF-GAMING-FX506LH-HACKINTOSH) |  | OpenCore | i5-10300H | NVIDIA GTX 1650 |
| Monterey-ASUS-GL552VX | [链接](https://github.com/aquistusfami/Monterey-ASUS-GL552VX-Hackintosh) |  | OpenCore | i5-6300HQ | Intel HD Graphics |
| 华硕 zx50jx4200                   | [链接](https://github.com/sxz799/zx50jx4200_hackintosh)      |                                                              |                                                              |
| 华硕 A407UB                       | [链接](https://github.com/xinguisoft/Hackintosh-EFI-Asus-A407UB/) |                                                              |                                                              |
| 华硕玩家国度 ROG 魔霸 2           | [链接](https://github.com/664235822/EFI-OpenCore)            |                                                              |                                                              |
| 华硕玩家国度枪神 3                | [链接](https://github.com/DongLinghe/ROG-SCAR-III-Hackintosh-EFI) |                                                              |                                                              |
| 华硕玩家国度 ROG 魔霸 3           | [链接](https://github.com/JOJOJ812/G531-hackintosh)          |                                                              |                                                              |
| Asus Vivobook 15 X1504ZA | [链接](https://github.com/jigyanshu-codes/ASUS-X1504ZA-AlderLake-Hackintosh) | | i5-1235U / Iris Xe 1536MB / Tahoe 26.7.2 + Sequoia + Sonoma |
| Asus VivoBook X1405ZA | [链接](https://github.com/Chylla555/ASUS-VivoBook-X1405ZA-Hackintosh-Tahoe) | | i3-1215U / Alder Lake / Tahoe 26 / OC 1.0.9 / MacBookPro16,2 |
| Asus VivoBook X510URR | [链接](https://github.com/framework-res/hackintosh-asus-vivobook-x510urr-tahoe) | | macOS Tahoe 26.x |
| Asus VivoBook 16X (K3605 / X1605) | [链接](https://github.com/Heitorpoggi/ASUS-VivoBook-16X-Hackintosh-) | | i5-12500H / Iris Xe 80EU / Tahoe |
| Asus TUF Gaming F15 FX507VV | [链接](https://github.com/leoxu0507-glitch/asus-fx507vv-tahoe-hackintosh) | | i7-13700H / RTX 4060 Metal 3 / AX201 / Tahoe（归档） |
| ASUS ROG Zephyrus G14 GA402XV (2023) | [链接](https://github.com/LLYSZY/GA402XV-Hackintosh-Sequoia) | [链接](https://github.com/LLYSZY/GA402XV-Hackintosh-Sequoia/blob/main/README.md) | Ryzen 9 7940HS / RTX 4060 NullMoth 2.9 / Sequoia 15.8.1 |
| ASUS Vivobook M3401QA（无畏Pro14） | [链接](https://github.com/islingyaoa/ASUS-M3401QA-Hackintosh-5800) | | Ryzen 7 5800H / Vega 8 / AX210 / 2880x1800 90Hz OLED / Tahoe |
| ASUS Vivobook Pro 14X OLED M7400QC | [链接](https://github.com/s17765152890-gif/asus-m7400qc-oled-brightness-case) | | Ryzen 7 5800H / NootedRed / OLED 亮度 AUX 修复 + 键盘背光 SSDT / Sequoia 15.8.1 |
| Asus Zenbook S 16 UM5606WA | [链接](https://github.com/NarYuki/zenbook-s16-um5606wa-hackintosh) | | Ryzen AI 9 HX 370 / Radeon 890M / Sequoia 15 可用、Tahoe 不稳 / OC 1.0.8 |
| Asus Vivobook 16X M1603QA | [链接](https://github.com/thejoker95/Ryzentosh-Asus-Vivobook-M1603QA-Ryzen-7-5800HS) | | Ryzen 7 5800HS / Radeon 1638 / Tahoe（Metal 加速，GPU reset 不稳） |
| Asus Vivobook 15 M1502YA | [链接](https://github.com/jacksproject/Vivobook-15-M1502YA-Hackintosh) | | Ryzen 7 7730U / Vega 8 / NootedRed 0.9.0 / MT7902 Wi-Fi / Tahoe |
| Asus X451CAP | [链接](https://github.com/XeroMz69/hackintosh-x451cap) | | i3-3217U / HD 4000 / ALC270 / OC 1.0.8 / Sonoma 14.8.9（OCLP 补丁，实验性） |
| Asus Vivobook X1605VA | [链接](https://github.com/samuelnotfound/Asus-X1605VA-Hackintosh-Tahoe) | | i5-13500H 与 i9-13900H 双版本 / Iris Xe（WhateverXe Graphics 0.4.6 + WhateverXe.kext 0.8.7）/ MT7902 不稳 / Sequoia & Tahoe / ASUS Control 面板（BIOS 305）+ Projects/ASUS 触摸板 UEFI 驱动 / 指纹不支持 |
| ASUS ExpertBook B1402CBA | [链接](https://github.com/kohakutiger/ASUS-B1402CBA-AlderLake-Hackintosh) | | i5-1235U / UHD 4628 Metal 2 / S0i3 深度睡眠 / HDMI 原生 / ALC256 / Intel Wi-Fi AirDrop / Tahoe 26.7.3 |
| Asus 天选 A15 FA507UV | [链接](https://github.com/shir0ki/FA507UV-Hackintosh) | | Ryzen 7 8845H + RTX 4060 / AX210 / ALC256 内置音频不可用 / NullMoth 3.3 / Tahoe 26.7.3 / MacBookPro16,2 |
| ASUS Vivobook 14 X1404ZA | [链接](https://github.com/380holic/x1404za-efi-hackintosh) | | i5-1235U Alder Lake / Iris Xe 1536MB（WhateverXe 0.7.0 patched + Graphics 0.4.0 / Metal 2）/ AppleALC layout 41 / MT7902 WTLWireless + SimpleMtkBtFw/Patcher + BlueToolFixup / macOS 版本 README 未注明 / MacBookPro16,2 |
| ASUS ExpertBook B1 B1403CVA | [链接](https://github.com/qtungnui07/core-5-120u-hackintosh) | | Core 5 120U（2P+8E）/ Iris Xe 1536MB（WhateverXe 0.9.0 patched + Graphics 0.4.6 + XeVP9 / Metal 2）/ CpuTopologyRebuild + ctrsmt=full + CPUFriend 1.3.0 / ALC256 layout 48（SimpleHDA 1.0.3）/ AX211 itlwm 2.3.0 + HeliPort / PixArt ASUP1200 I2C / Sequoia 15.8.5 & Tahoe 26.7.5 / MacBookPro16,2 |
| ASUS Vivobook 15 OLED K3502ZA | [链接](https://github.com/rongchuan17/ASUS-K3502ZA-Hackintosh) | | NootedGreen v32 基线 ASUS-K3502ZA-20261223-v32 / ForbiddenItlwm / Tahoe 26.7.1（25G241）/ MacBookPro16,2（CPU/GPU README 未注明） |
| ASUS TUF Gaming F15 FX506HC | [链接](https://github.com/iamstarboyyy/FX506HC-Tahoe) [链接](https://github.com/eun0115/TUF-Gaming-F15-FX506HC-Hackintosh) | | i5-11400H / UHD 620 + RTX 3050 / Tahoe 26.7.3 + Sequoia 15.8.5 / MacBookPro16,2 |
| ASUS ZenBook UX333FN | [链接](https://github.com/denizkaldirimci/ASUS-Zenbook-UX333FN-Hackintosh) | | i7-8565U / UHD 620 / MX150 / Sonoma 14.8 |
| ASUS 天选 6 Pro FA608PM | [链接](https://github.com/RivYayoi/FA608PM-Hackintosh-Drivers) | | Ryzen 9 8940HX / Radeon 610M + RTX 5060 双屏镜像 / RTL8852CE / Tahoe 26.7.5 / OC 1.0.9 |
| ASUS ZenBook Pro Duo 15 OLED UX582 | [链接](https://github.com/magnaprog/ASUS-ZenBook-Pro-Duo-15-OLED-UX582-Hackintosh) | | i9-10980HK / UHD 630 + RTX 3070（屏蔽省电）/ ScreenPad Plus / Tahoe 26.7.5 |

### DELL 戴尔

| 机型名称                                   | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **Alienware 外星人更多机型**               | [链接](https://github.com/RockJesus/Alienware-Hackintosh) [链接](https://github.com/RockJesus/rockjesus)    |                                                              | 引用自：RockJesus 维护的仓库 |
| Alienware 17 R4 i7-7700HQ                  | [链接](https://github.com/RockJesus/Alienware-17-R4-I7-7700HQ-MacOS-High-Sierra) | [链接](https://github.com/RockJesus/Alienware-17-R4-I7-7700HQ-MacOS-High-Sierra/blob/master/README.md) | 外星人 17 R4，网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Alienware Aurora-R7                        | [链接](https://github.com/jianghaizhi/DELL-Alienware-Aurora-R7-macOS) |                                                              |                                                              |
| Alienware-Aurora-R6/R7/R8                  | [链接](https://github.com/jianghaizhi/DELL-Alienware-Aurora-R7-macOS) |                                                              |                                                              |
| Alienware M15R2 | [链接](https://github.com/wfx1024/Alienware-M15-ALW15M-D4501B-hackintosh-opencore) | | |
| Dell Latitude E7440                        | [链接](https://github.com/ameeno/Dell-E7440-Hackintosh)      |                                                              |                                                              |
| Dell G3 3500                               | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/DELL/G3%2015%203500%20i7-10750h) |                                                              |                                                              |
| Dell G3 3579                               | [链接](https://github.com/tonyleelyy/OpenCore-Hackintosh-Dell-G3-3579) [链接](https://github.com/MicalShow/DELL-G3-3579-Opencore-Big-Sur) [链接](https://github.com/VersionZKP2356/Dell-G3-3579-OpenCore-Boot-File) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell G3 3590                               | [链接](https://github.com/shadowsss/hackintosh-Dell-3590)    |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell G3 3779                               | [链接](https://github.com/djlucas123456/Dell-G3-3779-Mojave-Catalina-Clover-) |                                                              |                                                              |
| Dell G5 5500                               | [链接](https://github.com/Forever331/Dell_G5_5500_Hackintosh_OpenCore) |                                                              |                                                              |
| Dell G5 5587                               | [链接](https://github.com/Sosueyakiko/Clover_EFI-For-DELL-G5-5587) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com)； |
| Dell G7 7588                               | [链接](https://github.com/geraldoandradee/Hackintosh-Dell-G7-7588) [链接](https://github.com/flyfeng2002/FYQ-Hackintosh) [链接](https://github.com/Juan-VC/Hackintosh-macOS-Dell-G7-7588) [链接](https://github.com/aksm-unmei/g7-7588-hackintosh) |                                                              | 网卡推荐: DW1560 (BCM94352Z芯片組), Fenvi BCM94352Z / BCM94360NG                              |
| Dell Inspiron 14 5447                      | [链接](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh) | [链接](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh/blob/master/README.md) | Dell-Ins-14-5447                                             |
| Dell Inspiron 14 7447                      | [链接](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh) | [链接](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh/blob/master/README.md) | Dell-Inspiron-14-7447                                        |
| Dell Inspiron 15 7000 (i7-8550U)           | [链接](https://github.com/athlonreg/Dell-Inspiron-15-7000-i7-8550u) |                                                              |                                                              |
| Dell Inspiron 3421                         | [链接](https://github.com/LocTran016/EFI)                    |                                                              |                                                              |
| Dell Inspiron 3442                         | [链接](https://github.com/kkzzhizhou/Dell-3443-Hackintosh)   | [链接](https://github.com/kkzzhizhou/Dell-3443-Hackintosh/blob/master/README.md) | Dell 3443                                                    |
| Dell Inspiron 15 3511 | [链接](https://github.com/aditdotid/Hackintosh-Dell-Inspiron-15-3511) | | OpenCore + 安装镜像 |
| Dell Inspiron 14 Plus 7430 | [链接](https://github.com/asmpupil/dell-inspiron-14-plus-7430-hackintosh) | | OC EFI + build notes |
| Dell Inspiron 3443                         | [链接](https://github.com/kkzzhizhou/Dell-3443-Hackintosh)   |                                                              |                                                              |
| Dell Inspriron 3459 | [链接](https://github.com/DUr3n/Dell-3459-OC) | | |
| Dell Inspriron 14 3467                     | [链接](https://github.com/b4iterdev/opencore-dell-inspriron-14-3467) |                                                              |                                                              |
| Dell Inspiron 3481                         | [链接](https://github.com/M3ggy-NX/Dell-Inspiron-3481-EFI-Opencore) |                                                              |                                                              |
| Dell Inspiron 3543                         | [链接](https://github.com/meikeeit/Hackintosh_Dell3543)      |                                                              |                                                              |
| Dell Inspiron 3559                         | [链接](https://github.com/WenQinghua/dell-Inspiron-3559-EFI) |                                                              |                                                              |
| Dell Inspiron 15 3567                      | [链接](https://github.com/osx86-ijb/Dell-Inspiron-15-3567-7th-Gen-Core-i3-7100u-macOS-BigSur) |                                                              |                                                              |
| Dell Inspiron 3568                         | [链接](https://github.com/YGQ8988/dell-3568)                 | [链接](https://github.com/YGQ8988/dell-3568)                 | Dell Inspiron 3568                                           |
| Dell Inspirion 15 3576                     | [链接](https://github.com/rootpx404/Dell-Inspirion-15-3576-OPenCore-efi) |                                                              |                                                              |
| Dell Inspiron 3583                         | [链接](https://github.com/Dhroko/HackintoshDell3583)         |                                                              |                                                              |
| Dell Inspiron 3647 | [链接](https://github.com/renanjoppert1/EFI_DELL_INSPIRON_3647_I5) | | |
| Dell Inspiron 3670                         | [链接](https://github.com/gopnikak47/Vostro3670_OpenCore)                                                             |                                                              |                                                              |
| Dell Inspiron 15R N5110 | [链接](https://github.com/Doregon/Inspiron-N5110-SNDB-Hackintosh) | | |
| Dell Inspiron 5370                         | [链接](https://github.com/dreamwhite/dell-inspiron-5370-hackintosh) |                                                              |                                                              |
| Dell Inspiron 14 5400 2-in-1               | [链接](https://github.com/robmagario/DELL-Inspiron-14-5400-2-in-1-LAPTOP-EFI) |                                                              | i3-1005G1                                                    |
| Dell Inspiron 5420                         | [链接](https://github.com/jasper-wan/Dell-Inspiron-5420-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 5447                         | [链接](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh) [链接](https://github.com/Jay-Wang-zechong/inspiron-14-5447-hacintosh-EFI-clover) |                                                              |                                                              |
| Dell Inspiron 5458 | [链接](https://github.com/icarolim/efi-Dell5458-OC-Monterey) | | |
| Dell Inspiron 5459                         | [链接](https://github.com/lzhoang2601/Dell-Insprison-5459-Hackintosh) [链接](https://github.com/juanxcueva/Dell-inspiron-5459-EFI) |                                                              |                                                              |
| Dell Inspiron 5488                         | [链接](https://github.com/daggeryu/DELL-inspiron-5488)       |                                                              |                                                              |
| Dell Inspiron 5491 2in1                    | [链接](https://github.com/Speeedo83/Dell-Inspiron-5491-2in1-Hakintosh) |                                                              |                                                              |
| Dell Inspiron 5493 / 5593 | [链接](https://github.com/xzz024/OC7.1-EFI-For-Dell-5593-Bigsur) | | |
| Dell Inspiron 5537                         | [链接](https://github.com/thedeadfish59/Dell_Inspiron_5537-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 5548(4528S)                  | [链接](https://github.com/yuppiesnotzhuhao/Hackintosh-Dell-Inspiron-5548) |                                                              |                                                              |
| Dell Inspiron 5557                         | [链接](https://github.com/Mr-Zhang-1/dell5557-bigsur-OC)     |                                                              | i5-6200U 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 5558                         | [链接](https://github.com/jance-hui/DELL-5558-EFI)           |                                                              |                                                              |
| Dell Inspiron 5559                         | [链接](https://github.com/YuZhangWang/Dell-Inspiron-i5-5559-Clover) |                                                              | Dell 5559                                                    |
|  |  | |  |
| Dell Inspiron 5566                         | [链接](https://github.com/matheusliraofficial/inspiron-5566-hackintosh) |                                                              |                                                              |
| Dell Inspiron 5567                         | [链接](https://github.com/MuntashirAkon/HackintoshDellInspiron5567) |                                                              | i3-7100u, Intel HD620                                        |
| Dell Inspiron 15-5567                         | [链接](https://github.com/DellZHackintosh/Dell-Inspiron-5567-OpenCore) |                                                              |                                                              |
| Dell Inspiron 5570                         | [链接](https://github.com/Mateo1234454545/Dell-5570-hackintosh) [链接](https://github.com/stayboogy/Hackintosh_Dell-Inspiron-5570_Catalina) |                                                              |                                                              |
| Dell Inspiron 5577                         | [链接](https://github.com/imAmouse/Clover-EFI-For-Dell-5577) [链接](https://github.com/Wmyaaa/Dell5577-hackintosh) |                                                              | Wmyaaa 版：i5-7300HQ / HD 630 / GTX 1050 4G 屏蔽 / macOS 10.12–12 / ALC256 + BCM94360CD |
| Dell Inspiron 5579 | [链接](https://github.com/trytosleep-354/Dell-Inspiron5579-2in1-Laptop-Hackintosh-BigSur11.1) | | |
| Dell Inspiron 5584                         | [链接](https://github.com/Hackintoshlifeit/DELL-Inspiron-5584) |                                                              |                                                              |
| Dell Inspiron 5593 | [链接](https://github.com/xzz024/OC7.1-EFI-For-Dell-5593-Bigsur) | | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 5680                         | [链接](https://github.com/EulerBlind/Dell-5680-EFI) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com)； |
| Dell Inspiron 7348                         | [链接](https://github.com/MoozIiSP/dell-7348-hackintosh)     |                                                              |                                                              |
| Dell Inspiron 7391                         | [链接](https://github.com/NotMexican/Dell-Inspiron-7391-Opencore-EFI) |                                                              |                                                              |
| Dell Inspiron 14 7447 Pandora              | [链接](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 7460 和 7560                 | [链接](https://github.com/xzhih/dell-7460-7560-hackintosh) [链接](https://github.com/HowieHye/Dell-7460-Hackintosh-OC)<br />[链接](https://github.com/allinu/Dell-7560-OC) | [链接](https://github.com/xzhih/dell-7460-7560-hackintosh/blob/master/README.md) | 戴尔 7460 和 7560，网卡推荐：[DW1820A](https://hackintosher.taobao.com)<br /> |
| Dell Inspiron 7472                         | [链接](https://github.com/ic005k/DELL7472)                   |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Dell Inspiron 7472/7572                    | [链接](https://github.com/lyngogogog/Dell-7472-7572-Hackintosh-EFI) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 7501 | [链接](https://github.com/jamieernest/Dell-Inspiron-7501-Hackintosh) | | 网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| Dell Inspiron 7537                         | [链接](https://github.com/Abbasm234/Dell-Inspiron-7537-Opencore-EFI) [链接](https://github.com/mino389/opencore-EFI-for-dell-7537-4210u-haswell) |                                                              |                                                              |
| Dell Inspiron 7548                         |                                                              |                                                              |                                                              |
| Dell Inspiron 7559                         | [链接](https://github.com/JiangHoumin/Dell_G3_3579_Hackintosh) <br />[链接](https://github.com/fengwenhua/dell-7559-hackintosh) [链接](https://github.com/worship76/dell7559_Hackintosh_BigSur) |                                                              | Dell 7559，网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 7560                         | [链接](https://github.com/ashishcomputing/Dell-Inspiron-7560-Hackintosh-Opencore) |                                                              |                                                              |
| Dell Inspiron 7567                         | [链接](https://github.com/Doapeat/Dell7567) [链接](https://github.com/osx86-ijb/osx86-ijb-Dell-Inspiron-15-7567-macOS-BigSur)<br />[链接](https://github.com/seathasky/Dell-Inspiron-7567-OC) [链接](https://github.com/mishailovic/Hackintosh-Dell-7567-OpenCore_Monterey) | [链接](https://github.com/mishailovic/Hackintosh-Dell-7567-OpenCore_Monterey/blob/main/README.md)                                                             |                                                              |
| Dell Inspiron 7570                         | [链接](https://github.com/duongle305/Dell-7570-Hackintosh)   |                                                              |                                                              |
| Dell Inspiron 7577                         | [链接](https://github.com/yakimka/Hackintosh-Dell-7577) [链接](https://github.com/lersy/Dell-7577-Hackintosh-macos-Opencore) |                                                              |                                                              |
| Dell Inspiron 7580 | [链接](https://github.com/queensferryme/Hackintosh-Dell-7580) [链接](https://github.com/ppjjhh/Hackintosh-Dell-Inspiron-7580) [链接](https://github.com/appstor678/Dell-Inspiron-15-7580-Hackintosh) | | 链接1和链接2支持`Big Sur`，链接3为 Whiskey Lake i5-8265U / MX150 屏蔽 / Sonoma–Sequoia |
| Dell Inspiron 15 7580 (i5-8265U) | [链接](https://github.com/appstor678/Dell-Inspiron-15-7580-Hackintosh) | | i5-8265U / MX150 屏蔽 / Sonoma 稳定、Sequoia 实验性 / OC 1.0.6 |
| Dell Inspiron 13Z 5323 | [链接](https://github.com/eun0115/Inspiron-13Z-5323-Hackintosh) | | i3-3217U / Monterey 12 / OC |
| Dell Inspiron 7586 | [链接](https://github.com/hacker1024/Dell-Inspiron-7586-Hackintosh) | | |
| Dell Inspiron 7590                         | [链接](https://github.com/lcyf9102s/dell-inspiron7590-i5-1050-hackintosh-cloverEFI) [链接](https://github.com/Pinming/Dell-Inspiron-7590-Hackintosh-Opencore)  <br /> [链接](https://github.com/vcvvvc/Dell-Inspiron-7590-Ventura) [链接](https://github.com/vcvvvc/Dell-Inspiron-7590-Monterey) [链接](https://github.com/vcvvvc/Dell-Inspiron-7590-OpenCore) |                                                              | 链接 2 支持`Big Sur` 链接 3 支持`Ventura` 链接 4 支持`Monterey`                                        |
| Dell Inspiron 7591                         | [链接](https://github.com/tctien342/Dell-Inspiron-7591-Hackintosh) [链接](https://github.com/Skimige/Inspiron-759x-Hackintosh) [链接](https://github.com/Pinming/Dell-Inspiron-7590-Hackintosh-Opencore) |                                                              | 链接 3 支持`Big Sur`                                         |
| Dell Latitude 3400 | [链接](https://github.com/davidfreitas-dev/EFI-Dell-Latitude-3400) | | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Latitude 3410 | [链接](https://github.com/WHCMrShi/Dell-Latitude-3410_Hackintosh) | |  |
| Dell Latitude 3440                         | [链接](https://github.com/Yash-Garg/OpenCore-Latitude3440-EFI) |                                                              |                                                              |
| Dell Latitude 3940 | [链接](https://github.com/BAHaunt/Dell-Latitude-3490-i5-7200u-Hackintosh) |  | OpenCore | i5-7200u | Intel HD Graphics |
| Dell Latitude 5175 | [链接](https://github.com/Shaw-fung/dell-5175-efi-opencore-oc) | | |
| Dell Latitude E5270                        | [链接](https://github.com/ijiki16/Dell-Latitude-E5270-OpenCore) |                                                              |                                                              |
| Dell Latitude 5300 | [链接](https://github.com/ahianf/dell-latitude-5300-hackintosh) [链接](https://github.com/Multi-Thee-Man/Dell-Latitude-5300-Hackintosh) | | Sequoia / Tahoe |
| Dell Latitude 5310 | [链接](https://github.com/daniel-pro/Latitude-5310-EFI) | | |
| Dell Latitude 5410 | [链接](https://github.com/jixifydev/opencore-dell-latitude-5410) [链接](https://github.com/k0d1r/Dell-Latitude-5410-OpenCore-EFI) [链接](https://github.com/amane1234/Latitude-5410-Opencore) |  | OpenCore<br />amane1234 版：P98G007，同一 EFI 亦覆盖 5310 / Sequoia + ForbiddenItlwm / 需先解 CFG-Lock 与 DVMT |
| Dell Latitude 5411                         | [链接](https://github.com/MokkaSchnalle/macOS-Dell-5411-5511) |                                                              |                                                              |
| Dell Latitude 5490 | [链接](https://github.com/BluePurplePro/Dell-Latitude-5490-8th-gen-Kaby-Lake-Refresh-Hackintosh) |  | OpenCore | i5-8250U | Intel UHD Graphics |
| Dell Latitude 5511                         | [链接](https://github.com/MokkaSchnalle/macOS-Dell-5411-5511) |                                                              |                                                              |
| Dell Latitude E5270                        | [链接](https://github.com/ijiki16/Dell-Latitude-E5270-OpenCore) |                                                              |                                                              |
| Dell Latitude E5280                        | [链接](https://github.com/xx569029747/EFI-For-Dell-Latitude-5280) |                                                              |                                                              |
| Dell Latitude E5290                        | [链接](https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER) | [链接](https://github.https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER/blob/master/README.md) | Dell-Latitude-5290                                           |
| Dell Latitude 5290 2-in-1                  | [链接](https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER) [链接](https://github.com/laofeng0476/dell-5290-hackintosh-efi) |                                                              | 链接 2：i5-8250U / Ventura 13.7.8 / MacBookPro15,2 |
| Dell Latitude 7400 2-in-1 | [链接](https://github.com/ian11nhl/Dell-Latitude-7400-2-in-1-Hackintosh-Opencore) | | OpenCore |
| Dell Latitude 7400 | [链接](https://github.com/rodofrias/Dell-Latitude-7400-Hackintosh) | | i7-8665U / UHD 620 / Tahoe / OC 1.0.6 |
| Dell Inspiron 14 Plus 7430 | [链接](https://github.com/asmpupil/dell-inspiron-14-plus-7430-hackintosh) | | OC EFI + build notes |
| Dell PowerEdge T40 | [链接](https://github.com/diatyo/dell-poweredge-t40-hackintosh) | | OC 1.0.9 / Sequoia |
| Dell Latitude E5400                        | [链接](https://github.com/gouiferda/dell-5400-hackintoch) [链接](https://github.com/Awjii/dell-latitude-5400-hackintosh) [链接](https://github.com/XenuPH/dell-latitude-5400)    |                                                              |                                                              |
| Dell Latitude E5430                        | [链接](https://github.com/osx86-ijb/Dell-Latitude-e5430-3rd-Gen-Core-i5-3210m-macOS-BigSur) |                                                              |                                                              |
| Dell Latitude E5440                        | [链接](https://github.com/alf45tar/Latitude-E5440-EFI-Partition) |                                                              | Dell E5440                                                   |
| Dell Latitude E5470                        | [链接](https://github.com/txt1994/dell_latitude5470_i7-6820hq) |                                                              |                                                              |
| Dell Latitude E5480 | [链接](https://github.com/anunna/Dell_Latitude_5480_EFI_OC) | | |
| Dell Latitude E5490                        | [链接](https://github.com/lijun215021/DELL-5490-hackintosh) [链接](https://github.com/novseje/dell-latitude-5490-hackintosh-clover) |                                                              |                                                              |
| Dell Latitude E5570 | [链接](https://github.com/misa198/dell-latitude-e5570-hackintosh) | | |
| Dell Latitude E5590 | [链接](https://github.com/marousis/Dell-5590-MacOS) [链接](https://github.com/mr-watterson/hackintosh-dell-5590) | | |
| Dell Latitude E5591                        | [链接](https://github.com/geowoden/DELL-Latitude-5591_osx-clover) |                                                              |                                                              |
| Dell Latitude E6230 | [链接](https://github.com/Hayafumi/dell-latitude-e6230-opencore) | | |
| Dell Latitude E6330                        |                                                              |                                                              |                                                              |
| Dell Latitude E6400 | [链接](https://github.com/ionbarbun-debug/Hackintosh-Dell-latitude-E6400) | | Clover 传统引导 / 2GB 限 Snow Leopard–Lion，4GB + Quadro NVS 160M 可 High Sierra |
| Dell Latitude E6430                        | [链接](https://github.com/kinoute/Hack-Dell-Latitude-E6430)  |                                                              |                                                              |
| Dell Latitude E6440 | [链接](https://github.com/afzl-wtu/Dell-E6440-Opencore-EFI) | | |
| Dell Latitude E7250                        | [链接](https://github.com/SkyrilHD/Dell-E7250-Hackintosh)    |                                                              |                                                              |
| Dell Latitude E7280                        | [链接](https://github.com/Lorys89/DELL_LATITUDE_7280) |
| Dell Latitude 7285 | [链接](https://github.com/widmonstertony/Dell-Latitude-7285-Hackintosh) | | |                                                              |                                                              |
| Dell Latitude E7370                        | [链接](https://github.com/mikeTOliu/dell-latitude7370-Hackintosh-EFI-backup) [链接](https://github.com/gazzmanzx6/OC_Dell_Latitude_7370) |                                                              |                                                              |
| Dell Latitude E7390                        | [链接](https://github.com/Swung0x48/Dell-Latitude-7490-Hackintosh-EFI) [链接](https://github.com/PurpleCrumpets/Hackintosh-Dell-Latitude-7390-2-in-1-OpenCore-EFI) [链接](https://github.com/guozenghuang/latitude-E7390-hackintosh) |                                                              | 基于 Latitude 7490。 不保证 7390 可用。（可在 issue 中提出 7390 的问题） |
| Dell Latitude 7210 | [链接](https://github.com/catp123g/Dell-Latitude-7210-OpenCore-Monterey) [链接](https://github.com/kuloryan1/dell-7210-hackintosh) |  | OpenCore | i7-10610U / Sonoma + Sequoia |
| Dell Latitude 5580 | [链接](https://github.com/ixmaelx/Dell-Latitude-5580-Hackintosh) |  | OpenCore | i7-7820HQ | Intel HD Graphics |
| Dell Latitude 7410 | [链接](https://github.com/abbasabidii/Dell-Latitude-7410-Hackintosh-OC) | |  |
| Dell Latitude E7440                        | [链接](https://github.com/ameeno/Dell-E7440-Hackintosh)      |                                                              |                                                              |
| Dell Latitude E7450                        | [链接](https://github.com/rahmadsandy/Dell-E7450-DW1530-Catalina) |                                                              |                                                              |
| Dell Latitude E7470                        | [链接](https://github.com/adityabakare/macOS-Dell-Latitude-E7470) |                                                              | PRECISION 7710可用      |
| Dell Latitude E7480                        | [链接](https://github.com/TranNgocKhoa/Dell-Latitude-E7480-Hackintosh) [链接](https://github.com/Lovely-XPP/Dell-Latitude-E7480-Hackintosh)|                                                              |                                                              |
| Dell Latitude E7490                        | [链接](https://github.com/Swung0x48/Dell-Latitude-7490-Hackintosh-EFI) |                                                              |                                                              |
| Dell Latitude 7420 | [链接](https://github.com/log1cs/opencore-latitude7200) [链接](https://github.com/amirrhamzh/Dell-Latitude-7420-EFI) |  | OpenCore / i5-1145G7 + Iris Xe / Sequoia 15.8.3 / OC 1.0.8 |
| Dell Latitude 7290 | [链接](https://github.com/Chopper12320/Latitude7290Hackintosh) |  | i7 vPro 四核 / UHD 620 / Sequoia 15.8 / 原装 Intel 网卡 |
| Dell OptiPlex 780 | [链接](https://github.com/Lost-Entrepreneur439/optiplex-780-mt-hackintosh) |  | OpenCore |
| DELL Optiplex 3040 | [链接](https://github.com/Sanqing678/DELL-Optiplex-3040-Hackintosh) |  | OpenCore | i5-6600T | Intel HD Graphics |
| Dell OptiPlex 3020 MT | [链接](https://github.com/mokk731/Dell-Optiplex-3020MT-OpenCore-EFI) | | 最高支持 Monterey 12 |
| Dell Latitude 7480 | [链接](https://github.com/agmonetti/Hackintosh-Dell-Latitude-7480) |  | OpenCore | i7-7600U | Intel HD Graphics |
| Dell OptiPlex 3050                         | [链接](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI) [链接](https://github.com/superleeyom/Hackintosh-Dell-OptiPlex-3050-OpenCore)<br />[链接](https://github.com/Xhichn/Hackbook_MECHREVO_Umi_Pro_II) | [链接](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI/blob/master/README.md) |                                                              |
| Dell OptiPlex 3060                         | [链接](https://github.com/Drovosek01/hackintosh_DELL_OptiPlex_3060_i5-8500) |                                                              |                                                              |
| Dell OptiPlex 3060 MFF                     | [链接](https://github.com/Lorys89/DELL_OPTIPLEX_3060_MFF)    |                                                              |                                                              |
| Dell Optiplex 5040                         | [链接](https://github.com/lsc1978/Optiplex-5040-EFI-OC) [链接](https://github.com/lsc1978/Optiplex-5040-EFI-CLOVER) |                                                              |                                                              |
| Dell Optiplex 7020                         | [链接](https://github.com/zearp/optimac)                     |                                                              |                                                              |
| Dell OptiPlex 7070 MFF                     | [链接](https://github.com/liaoyudong2/Dell-7070-mff-hackintosh) [链接](https://github.com/WT2072861996/DELL-OptiPlex-7070-OpenCore1.0) | [链接](https://github.com/webleon/Hackintosh-OptiPlex-7070-MFF)                                                              |  OC引导，支持 Big Sur / Monterey                                                           |
| Dell OptiPlex 5070 MFF | [链接](https://github.com/amiter/opencore-dell-optiplex-5070-micro) | | 5070 / 7070 MFF / OpenCore |
| Dell OptiPlex 7070 SFF                     | [链接](https://github.com/webleon/Hackintosh-OptiPlex-7070-SFF) |                                                              | OC引导，支持 Big Sur / Monterey                                                             |
| Dell OptiPlex 9020                         | [链接](https://github.com/kyroschow/Dell-Optiplex-9020-Hackintosh-Clover-EFI) |                                                              |                                                              |
| Dell OptiPlex 9020 USFF                    | [链接](https://github.com/Lorys89/DELL_OPTIPLEX_9020_USFF)   |                                                              |                                                              |
| Dell OptiPlex 9020 OpenCore                | [链接](https://github.com/li3p/dell-optiplex-9020-hackintosh-opencore) [链接](https://github.com/Giorgioheinz/optiplex9020-tahoe-opencore-efi) | [链接](https://github.com/li3p/dell-optiplex-9020-hackintosh-opencore/blob/master/README.md) | 支持 MT/SFF/USFF/Micro 所有机型                              |
| Dell Precision 5510                        | [链接](https://github.com/soulomoon/Dell-Precision-5510-OSX) [链接](https://github.com/PLChinDev/Dell-Precision-5510-Mojave) [链接](https://github.com/harshavardhanr05/Dell-Precision-5510-Opencore-Tahoe) |                                                              | Dell-Precision-5510<br />链接 3 支持 Tahoe / Sequoia |
| Dell Precision 5560 | [链接](https://github.com/tueminh192/Dell-5560-Hackintosh) | |  |
| Dell Precision 5591                        | [链接](https://github.com/n0faith/Dell-Precision-5591-Hackintosh) |                                                              |                                                              |
| Dell Precision 5540 | [链接](https://github.com/sambow23/Dell-Precision-5540-macOS) | | i7-9850H / UHD 630 + Quadro T1000 / AC 9260 / Sequoia 15.7.5 / 15.6" 4K 触屏 / NixOS macOS 双系统 |
| Dell Precision M3800<br />Dell XPS 15-9530 | [链接](https://github.com/syscl/M3800)                       | [链接](https://github.com/syscl/M3800/blob/M3800/README.md)  | Dell M3800 和 XPS 9530                                       |
| Dell Precision 7520 | [链接](https://github.com/TECHNIKVERBOT/Dell-Precision-7520-OpenCore) |  |  |
| DELL VOSTRO 14 3401 | [链接](https://github.com/callmeumm/Dell-Vostro-14-3401-Hackintosh) | | |
| Dell Vostro 3468                           | [链接](https://github.com/ahianf/dell-vostro-3468-hackintosh) |                                                              |                                                              |
| Dell Vostro 3490                           | [链接](https://github.com/FaneCH/Vostro-3490-hackintosh) [链接](https://github.com/StefanChimu/Vostro-3490-hackintosh) |                                                              | I5-10210u                                                    |
| Dell Vostro 3568                           | [链接](https://github.com/hsed-sys/vostro-3568-clover-efi)   |                                                              |                                                              |
| Dell Vostro 3578                           | [链接](https://github.com/ABCDFAS/dell-vostro-3578-hackintosh-clover-efi) [链接](https://github.com/ABCDFAS/hackintosh-vostro-3578-opencore-EFI) |                                                              |                                                              |
| Dell Vostro 3667 | [链接](https://github.com/Goodmorningmm/Hacktonish-Vostro-3667-EFI) | | |
| Dell Vostro 5370                           | [链接](https://github.com/hellmonky/Hackintosh/tree/master/dell-vostro-5370) |                                                              |                                                              |
| Dell Vostro 5471                           | [链接](https://github.com/Lorys89/DELL_VOSTRO_5471)          |                                                              |                                                              |
| Dell Vostro 5401 (ICE-LAKE)                | [链接](https://github.com/Lorys89/Dell_Vostro_5401-ICE-LAKE) |                                                              |                                                              |
| Dell Latitude 5401 | [链接](https://github.com/TeksuSiK/hackintosh-5401) | | i7-9850H / UHD 630 / Fenvi BCM94360NG / Sequoia 15.5 / OC 1.0.5 + OCLP / SMBIOS MacBookPro16,3（仓库已归档） |
| Dell Vostro 14 5490                        | [链接](https://github.com/msdnna/Dell-Vostro-14-5490-Hackintosh) |                                                              | i5-10210U / **i7-10510U**                                    |
| Dell Vostro 5568                           | [链接](https://github.com/dungnt11/dell-5568-efi-10.15.6)    |                                                              |                                                              |
| Dell Vostro 5581                           | [链接](https://github.com/nghetienhiep/Dell-Vostro-5581-Hackintosh) |                                                              |                                                              |
| Dell Vostro 5590 | [链接](https://github.com/andreibleortu/Dell-Vostro-5590-Hackintosh-EFI) | | 据说适用于 Inspiron 5490/5498/5590/5598 |
| Dell XPS 15 7590                           | [链接](https://github.com/daliansky/XPS15-7590-Hackintosh) [链接](https://github.com/gorquan/OC-XPS-7590) [链接](https://github.com/rickyramadhan/xps-15-7590-hackintosh-opencore) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Dell XPS13 9343                            | [链接](https://github.com/SiGae/macOS-Mojave-on-xps-13-9343) | [链接](https://github.com/haos001/XPS13-9343-Clover)         |                                                              |
| Dell XPS 9350                              | [链接](https://github.com/syscl/XPS9350-macOS) [链接](https://github.com/andrerds/efi-big-sur-mb-asus-M5A97) | [链接](https://github.com/syscl/XPS9350-macOS/blob/master/README.md) | Dell XPS 9350                                                |
| Dell XPS 9360                              | [链接](https://github.com/KurococLiu/DELL-XPS13-9360) [链接](https://github.com/hoanX/xps13-9360-i7-7560u)<br />[链接](https://github.com/ymmshi/XPS-9360) [链接](https://github.com/MasonGao/XPS-9360-Hackintosh) <br />[链接](https://github.com/the-marcus/XPS-9360-hackintosh) [链接](https://github.com/the-darkvoid/XPS9360-macOS) <br />[链接](https://github.com/0xHJK/XPS13-9360-i5-8250U-macOS) [链接](https://github.com/samuelshi/XPS13-9360) | [链接](https://github.com/ymmshi/XPS-9360/blob/master/README.md) | Dell XPS 9360，网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Dell XPS 9370                              | [链接](https://github.com/jieelin/XPS9370-Hackintosh)        |                                                              |                                                              |
| Dell XPS 9380                              | [链接](https://github.com/wdubaiyu/Hackintosh-Dell-XPS-9380) |                                                              |                                                              |
| Dell XPS 15 9500 | [链接](https://github.com/zspherez/Dell-XPS-9500-4K-UHD-Monterey) [链接](https://github.com/jkbuha/XPS-9500-CometLake-OpenCore) | | 4K<br />jkbuha 版 Tahoe 26.2 / OC 1.0.7 / MacBookAir9,1 |
| Dell Precision 5550 | [链接](https://github.com/SanelL112/precision-5550-hackintosh-tahoe) | | i7-10750H / UHD 630 / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,1 |
| Dell XPS 13 7390 | [链接](https://github.com/Markus-StLine/xps13-7390-tahoe) | | i7-10510U / UHD 630 / AX200 / Tahoe 26.7.3 / OC 1.0.8 |
| Dell XPS 13 9310 | [链接](https://github.com/cuadra8998/Dell-XPS-9310-Hackintosh-OpenCore) | | i7-1185G7 / Iris Xe / ALC289 SoundWire / Tahoe / OC 1.0.9 |
| Dell XPS 15 9520 | [链接](https://github.com/jkbuha/XPS-9520-AlderLake-OpenCore) | | i9-12900HK / Alder Lake / Ventura 13.6.9 / OC 1.0.1 / MacBookAir9,1 |
| Dell XPS 15 9530 (2023) | [链接](https://github.com/maxt1907/dell-xps-9530-hackintosh) | | i7-13700H / Iris Xe A7A0 / WhateverXe DSC / Tahoe 26.7.3 |
| Dell XPS 15z (L511z) | [链接](https://github.com/jkbuha/XPS-15z-SandyBridge-OpenCore) | | Sandy Bridge / Monterey 12.7.6 / OC 1.0.3 / MacBookPro8,2 |
| Dell XPS 9530                              | [链接](https://github.com/the-darkvoid/XPS9530-OSX/tree/10.13) | [链接](https://www.tonymacx86.com/threads/guide-dell-xps-9530-clover-uefi-hotpatch.235558/) | XPS 9530                                                     |
| Dell XPS 9550                              | [链接](https://github.com/wmchris/DellXPS15-9550-OSX) [链接](https://github.com/corenel/XPS9550-macOS)[链接](https://github.com/xxxzc/xps15-9550-macos) | [链接](https://github.com/wmchris/DellXPS15-9550-OSX/blob/10.14/README.md) [链接](https://github.com/corenel/XPS9550-macOS/blob/master/README.md) | Dell XPS 9550                                                |
| Dell XPS 9559                              | [链接](https://github.com/darwinboaventura/Dell-XPS-9559-EFIs) |                                                              |                                                              |
| Dell XPS 9560                              | [链接](https://github.com/gunslinger23/XPS15-9560-High-Sierra) | [链接](https://github.com/gunslinger23/XPS15-9560-High-Sierra/blob/master/README.md) | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 9570                              | [链接](https://github.com/Xigtun/xps-9570-mojave) [链接](https://github.com/bavariancake/XPS9570-macOS) <br />[链接](https://github.com/LuletterSoul/Dell-XPS-15-9570-macOS-Mojave) |                                                              | 感谢：[LuletterSoul](https://github.com/LuletterSoul) 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 13 9300                           | [链接](https://github.com/leon0410898/XPS13-9300-hackintosh) |                                                              | i7-1065G7                                                    |
| Dell Inspiron 7586                           | [链接](https://github.com/hacker1024/Dell-Inspiron-7586-Hackintosh) |                                                              |                                                    |
| Dell G7 7588                              | [链接](https://github.com/rex-lapis/Hackintosh-Dell-G7-7588-OpenCore) [链接](https://github.com/abnerteles-it2a/Dell-G7-7588-Hackintosh-Tahoe) |                                                              |                                                              |
| Dell Precision 7530 7540 7730 7740                  | [链接](https://github.com/lulu-gh/Dell-Precision-E7530-Prototype-OpenCore) |                                                              |       默认是7530工程机EFI，用于量产机型先看说明再安装；默认配置支持AMD独显，用集显自行屏蔽或者换硬件        |
| Dell Precision 7740 (量产) | [链接](https://github.com/lingion/Dell-Precision-7740-OpenCore-EFI) | [链接](https://github.com/lingion/Dell-Precision-7740-OpenCore-EFI/blob/main/README.md) | i7-9750H + AMD WX7130 混合显卡, S3 睡眠, OpenCore |
| Dell-Optiplex-3020MT | [链接](https://github.com/mokk731/Dell-Optiplex-3020MT-OpenCore-EFI) |  | OpenCore | i5-4570S | Intel HD Graphics |
| opencore-efi | [链接](https://github.com/silviuardeleann/opencore-efi) |  | OpenCore |
| Dell-Inspiron-14-5490 | [链接](https://github.com/l1n-dev/Dell-Inspiron-14-5490-OpenCore) |  | OpenCore | i5-10210U | Intel UHD Graphics |
| Dortania | [链接](https://github.com/IMAXZ/OpenCore-Dortania-EFI) |  | OpenCore | Ryzen 5 3600X |
| Dell-Latitude-7490 | [链接](https://github.com/Spikesee3/Dell-Latitude-7490-EFI-Hackintosh) |  |  |
| Gigabyte Z370XP | [链接](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z370XP-SLI-i7-8700-RX-590-iGPU-BCM94360-20260710-PUBLIC) |  | OpenCore | i7-8700 | Intel UHD Graphics |
| Dell Inspiron 14 7472 | [链接](https://github.com/kaelthasmanu/EFI-Hackintosh-Dell7472) | | UHD 620 / Tahoe / OC（i5-8250U 级 Kaby Lake 平台） |
| Precision T1700 | [链接](https://github.com/Lost-Entrepreneur439/precision-t1700-hackintosh) |  | OpenCore | Xeon |
| Dell Latitude 5320 | [链接](https://github.com/riffallday/Dell-5320-Hackintosh) |  | i5-1135G7 / Iris Xe / macOS Tahoe 26.7.1 / 日常可用 |
| Dell Vostro 3420 | [链接](https://github.com/yangweijie/Dell-Vostro-3420-Hackintosh) |  | i5-1135G7 / Iris Xe / Tahoe 26.7.2 / 内屏+WiFi+BT+睡眠 |
| Dell i5-1240P (Iris Xe) | [链接](https://github.com/axiao11aa/Hackintosh-i5-1240P-IrisXe-EFI) | | i5-1240P / Iris Xe 8086:46A6 1536MB（Metal 2）/ 16GB / 2560×1600 eDP / WhateverXe 0.8.0 + WhateverXe Graphics 0.4.1（AppleIntelTGLCompat）/ AirportItlwm + Intel 蓝牙 / SimpleHDA 1.0.3 / Tahoe 26.7.4 / MacBookPro16,2（日常偏卡） |
| Dell Precision 5520 | [链接](https://github.com/GUNNERSx/Dell-Precision5520-hackintosh) |  | OC 1.0.8 / Win+macOS+Ubuntu 三系统 / MacBookPro16,4 |
| Dell Inspiron 15 5510 | [链接](https://github.com/ClaudevanAndrade/Dell-Inspiron-5510-Hackintosh) | | i7-11390H Tiger Lake-H35 / Iris Xe 8086:9A49 + MX450 10DE:1F97 / 32GB / ALC236 layout 69（AppleALC + SimpleHDA）/ WhateverXe 0.9.0 Custom Dell V5.4 + Graphics 0.4.6 + NullMoth/NVOffload / Goodix 1.0.0 指纹（非 Touch ID）/ CNVi 8086:A0F0 / OC 1.0.8 / Tahoe 26.7.3（25G342）/ MacBookPro16,2（仅文档与补丁，不含 EFI） |
| Dell Precision 3551 | [链接](https://github.com/becoolio/Precision-3551-Hackintosh) | | i5-10400H Comet Lake-H / UHD 630 fb 0x3EA50009（Metal 3）/ 32GB DDR4-2933 / ALC236 layout 11（alcid=11 -igfxblr）/ I219-LM + CNVi / PrecisionHID I2C 触控板 / OC 1.0.9 / Sequoia 15.8.3 / MacBookPro16,1 |
| Dell Latitude 3300 | [链接](https://github.com/tyom1ch/Dell-3300-Hackintosh-EFI) | | i5-8265U / UHD 620 / ALC236 / CNVi / Sequoia 15.8.5 / OC 1.0.6 / MacBookPro15,2 |
| Dell Vostro 16 5630 | [链接](https://github.com/stonecoble97-arch/Dell-Vostro-5630-Hackintosh) | | i7-1360P / Iris Xe / Tahoe / 内置数字麦克风修复 + SMBIOS 生成脚本 |
| Inspiron 3505 | [链接](https://github.com/zimboU73/inspiron3505mac) | | R5 3450U / Vega 8 2GB / 8GB DDR4 / macOS 12 Monterey / MacBookPro16,2 / Experimental |

### Gigabyte 技嘉

| 机型名称           | 发布地址                                                 | 教程地址                                                                    | 备注 |
| ------------------ | -------------------------------------------------------- | --------------------------------------------------------------------------- | ---- |
| for H310 | [链接](https://github.com/artsbyankit/hackintosh-opencore-guides) |  | OpenCore | i5-8400 | AMD Radeon RX 6600 |
| Aorus Z790 | [链接](https://github.com/maxpicelli/EFI-Clover-5173-Aorus-Z790-Elite-AX-Aorus-RX-6900-XT) |  | Clover | i9-13900K | AMD Radeon RX 6900 |
| Gigabyte Aero 15X  | [链接](https://github.com/zacmks/Hackintosh-Aero-15X)    | [链接](https://github.com/zacmks/Hackintosh-Aero-15X/blob/master/README.md) |      |
| Gigabyte Aero 15W  | [链接](https://github.com/Errrneist/Hackintosh-Aero-15W) |                                                                             |      |
| GIGABYTE B560M | [链接](https://github.com/krismint/GIGABYTE-B560M-11500-RX6800) |  | OpenCore | i5-11500 | AMD Radeon RX6800 |
| GIGABYTE B650M-D3HP | [链接](https://github.com/akirakani-kei/7950X-6650XT-B650M-Hackintosh) |  | OpenCore | Ryzen 9 7950X |
| COLORFIRE B650M | [链接](https://github.com/KawaiiHachimi/B650M-9900X-7800XT-hackintosh) | | Ryzen 9 9900X + RX 7800 XT / Tahoe 26.7.x |
| Gigabyte Sabre 15K | [链接](https://github.com/gnehs/Sabre15KClover)          |                                                                             |      |
| Gigabyte Z490 Visison | [链接](https://github.com/5T33Z0/Gigabyte-Z490-Vision-G-Hackintosh-OpenCore) |  | OpenCore | i9-10850K |
| Gigabyte-Z390M-GAMING | [链接](https://github.com/BenjaminX/Hackintosh-Gigabyte-Z390M-GAMING)          |                                                                             |      |

### Hasee 神舟

| 机型名称                                  | 发布地址                                                     | 教程地址                                           | 备注                                                         |
| ----------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------------------------------ |
| 神舟 A480B                                | [链接](https://github.com/wklxd/A480B)                       |                                                    |                                                              |
| 战神 K610D-i5D3                           | [链接](https://github.com/1zilc/K610d-i5-d3-10.14.5-efi-clover) |                                                    |                                                              |
| 战神 K650D                                | [链接](https://github.com/wklesss/k650D-Hackintosh)          |                                                    | 战神 K650D                                                   |
| 战神 K650D-SL5S1                          | [链接](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1800662) | [链接](https://blog.nyaasu.top/front-end/111.html) | EFI 文件部分有效，无线网卡和电池无法驱动                     |
| 战神 K650D-i5D2                           | [链接](https://github.com/ivothgle/Hackintosh)               |                                                    |                                                              |
| 战神 K670C-g6a1                           | [链接](https://github.com/nitokris/nb50tg-opencore)          |                                                    | 蓝天 nb50tg                                                  |
| 战神 K670D (Clevo W650KJ1/KK1) | [链接](https://github.com/celeron633/HASEE-K670D_Hackintosh) | | i5-9500 / UHD 630 / Tahoe 26 测试中 / OC 1.0.8 |
| 战神 K680E-G6D1                           | [链接](https://github.com/Vnzen/Hackintosh_hasee_k680e-g6d1_clover) [链接](https://github.com/zhboat/k680e-g6d1_Hackintosh) |                                                    |                                                              |
| 战神 K770E-i7D1                           | [链接](https://github.com/Gitawake/Hasee-K770e-i7-D1-Clover) |                                                    | 准系统型号：蓝天 P170SM-A                                    |
| 战神 Z6-SL5D1                             | [链接](https://github.com/Measureless/Hackintosh_Hasee_Z6-SL5D1) |                                                    | 准系统型号： 蓝天 N151RD-HM170                               |
| 战神 Z7-KP7D1 <br> Z7-KP7S1               | [链接](https://github.com/ConnersHua/Clevo-P65xHP-Hackintosh) [链接](https://github.com/hevervie/Hackintosh_HASEE_Z6-KP7S1)<br />[链接](https://github.com/houyp1116/Z7-KP7S1-EFI) |                                                    | 准系统型号：蓝天 P65xHP                                      |
| 战神 Z7-SP5D1                             | [链接](https://github.com/moonheart/Hackintosh-P65xRP6-Z7-SP5D1) |                                                    |                                                              |
| 战神 Z7(M)-KP7/5GZ                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CN6X, GK5CN5X                            |
| 战神 Z7(M)-KP7/5Z                         | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CN6X, GK5CN5X                            |
| 战神 Z7-KP7EC                             | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GJ5CN64                                     |
| 战神 Z7(M)-KP7/5GC                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GJ5CN64, GI5CN54, by @kirainmoe             |
| 战神 Z7M-KP5GC                            | [链接](https://github.com/CharlesZhou959/Hasee-Z7M-KP5GC-Hackintosh) |                                                    | 准系统型号：同方 GI5CN54, by @CharlesZhou959                 |
| 战神 Z7(M)-KP7/5GA                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GJ5CN64, GI5CN54                            |
| 战神 Z7(M)-KP7/5GE                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GJ5CN64, GI5CN54                            |
| 战神 Z7(M)-KP7/5GH                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GJ5CN64, GI5CN54                            |
| 战神 Z7-CT7/5GK                           | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CP6X                                     |
| 战神 Z7-CT7PRO | [链接](https://github.com/gawinwong/Hackintosh) | [链接](https://github.com/gawinwong/Hackintosh/blob/main/Docs/%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B.md) | i7-9750H / UHD 630 + GTX 1660 Ti / HM370 / 准系统 PB50_70RF(RDRC) |
| 战神 Z7M-CT7GS                            | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CP5X                                     |
| 战神 Z7(M)-CT7/5GA                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CP6V, GK5CP5V                            |
| 战神 Z7(M)-CT7/5VH                        | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK5CP6V, GK5CP5V                            |
| 战神 G7-CT7VK                             | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK7CP6R                                     |
| 战神 G7-CT7RA                             | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)    | [链接](https://www.bilibili.com/video/av81263778)  | 准系统型号：同方 GK7CP6R                                     |
| Kodlix GD70（神舟定制） | [链接](https://github.com/stefanospin7/kodlix-gd70-hackintosh-tahoe) | | i7-12650H / macOS Tahoe 26.7.2 / OC 1.0.8 / 实验性（GPU 挂起+唤醒问题） |
| 战神 Z7(M)-CT7/5NA                        | [链接](https://github.com/bufsnake/Z7-CT7NA-HackIntosh)      |                                                    | 准系统型号： 蓝天 NH50Rx                                     |
| 战神 Z7(M)-CT7/5NA (NK/NT)                | [链接](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [链接](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | 准系统型号：蓝天 NH5xRD/RC/RA/RH(Q)                          |
| 战神 G7-CT7NA (NK/NT)                     | [链接](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [链接](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | 准系统型号：蓝天 NH70RD_RC_RA_RH(Q)                          |
| 战神 G8-CT7NA (NK/NT)                     | [链接](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [链接](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | 准系统型号：蓝天 NH70RD_RC_RA_RH(Q)                          |
| 战神 G8-CU7NA                             | [链接](https://github.com/caoying827/OC)                     |                                                    | 准系统 NHxxDCDD                                              |
| 战神 GX8-CP5/CR6                          | [链接](https://github.com/JokerHYC/P775TM-HACKINTOSH)        |                                                    | 准系统型号：蓝天 P775TM <br> 未来人类 X711，炫龙 V87 等使用蓝天 p775tm 模具的 10 系显卡都支持 |
| 战神 Z6-KP7S1                             | [链接](https://github.com/hevervie/Hackintosh_HASEE_Z6-KP7S1) |                                                    |                                                              |
| 战神 ZX7-CP5SC                            | [链接](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [链接](https://bavelee.cn/archives/60.html)        | 准系统型号：蓝天 NB50/60 TJ1/TK1                             |
| 战神 ZX6-CP5S1                            | [链接](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [链接](https://bavelee.cn/archives/60.html)        | 准系统型号：蓝天 NB50/60 TJ1/TK1                             |
| 战神 ZX6-CU5DA                            | [链接](https://github.com/ludas114343/ZX6-CU5DA-Hackintosh-EFI) | | OpenCore EFI（仓库仅含 EFI，未标注 macOS 版本）              |
| 战神 K680E-G6E3/G6D3                      | [链接](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [链接](https://bavelee.cn/archives/60.html)        | 准系统型号：蓝天 NB50/60 TJ1/TK1                             |
| 战神 TX7-CT5DS                            | [链接](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1843619&highlight=%C9%F1%D6%DB) |                                                    | 准系统型号：蓝天 N960TC                                      |
| 战神 Z7M-KP7GT                            | [链接](https://github.com/Xin9912/Hackintosh)                |                                                    |                                                              |
| Hases-z7-kp7sc                            | [链接](https://github.com/Bluestar-coder/Hases-z7-kp7sc-10.15.4-OC) |                                                    |                                                              |
| 精盾 U47T1                                | [链接](https://github.com/zhuchuanwu/haseeu47t1)             |                                                    |                                                              |
| 精盾 T96E                                 | [链接](https://github.com/L0ngxhn/Hackintosh-Hasee-T96E)     |                                                    | 准系统型号：蓝天 P950EP6                                     |
| 精盾 K590S                                | [链接](https://github.com/JokerHYC/K590S-HACKINTOSH)         |                                                    | 准系统型号： 蓝天 W350ET                                     |
| 战神 Z7(M)-CT7(5NA/NK/NT)/G7/G8-CT7-NA-NK | [链接](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | 准系统型号： 蓝天 NH50,NH70Rx 系列                           |
| 战神 Z7-SP7S2                             | [链接](https://github.com/tilkofjin/blackMac) [链接](https://github.com/tilkofjin/HASEE-Z7-SP7S2-BigSur) |                                                    |                                                              |
| 战神 Z8-CT7NA | [链接](https://github.com/z744dx79jq-ux/shenzhou-z8-ct7na-hackintosh) | | i7-9750H / UHD 630 + RTX 2060 NullMoth 1401 / MacBookPro16,1 / macOS 15.8.3 / BIOS 1.07.12 勿刷 1.07.13 |

### HP 惠普

| 机型名称                                        | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ----------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| HP ProBook 4x30s | [链接](https://github.com/ubihazard/probook-4x30s-oc) |  | OpenCore |
| HP 15s-dy0xxx | [链接](https://github.com/Emilelu/Hackintosh-EFI-HP-15s-dy0xxx) | | i7-8565U / UHD 620 / Tahoe |
| HP 15s-du1040tx | [链接](https://github.com/Nguyen12345tt/OpenCore-HP-15s-du1040tx-hackintosh) | | OC / macOS |
| HP ZBook Power G10 | [链接](https://github.com/EnormousKnob/zbook-g10-hackintosh) | | i7-13700H / Tahoe / eDP 内屏修复 |
| HP ENVY x360 13-bf0xxx | [链接](https://github.com/lamjiidii1/HP-Envy-X360-13bf0xxx-EFI) | | Sequoia 15.8.2 / Tahoe 26.7.1 |
| HP EliteBook 830 G7 (Tahoe) | [链接](https://github.com/reyaansh-mishra/HP-Elitebook-G7-830-Hackintosh) | | macOS Tahoe 实测 |
| HP EliteBook x360 1030 G3 | [链接](https://github.com/Spgtx/hp-elitebook-1030-g3-hackintosh) | | macOS Sequoia + Kali 双系统 / 自定义 ACPI 补丁 |
| HP Elite x2 1012 G2 | [链接](https://github.com/yjmd2222/HP-Elite-X2-1012-G2-Hackintosh) | | i5-7300U / HD 620 / BCM94360NG / 2736x1824 / 已归档（Thunderbolt 3 见单独分支） |
| HP ProBook 450 | [链接](https://github.com/ksajolaer/HP-ProBook-450-G1-EFI) |  | OpenCore |
| Galaxy-Book-5-Ultra-7-NT750XHD | [链接](https://github.com/NiSeullent/EFI-Galaxy-Book-5-Ultra-7-NT750XHD) |  | OpenCore |
| c1073d | [链接](https://github.com/br3zil/HP-Pavilion-Gaming-15-ec1073dx-EFI) |  | OpenCore | Ryzen 5 4600H | NVIDIA GTX 1650 |
| HP ProBook 4x40s | [链接](https://github.com/ubihazard/probook-4x40s-oc) |  | OpenCore |
| AIERXUAN-Z2 | [链接](https://github.com/Sanqing678/AIERXUAN-Z2-Hackintosh) |  | OpenCore | i7-8750H | NVIDIA GTX 1050 |
| Amd-Ryzen-3500U | [链接](https://github.com/IM-SPYBOY/Amd-Ryzen-3500U-Hackintosh-) |  | OpenCore | Ryzen 3500U |
| hckintosh_AMD 13 | [链接](https://github.com/luuconghoangnam/hckintosh_AMD_MacOS13) |  | OpenCore | Ryzen 7 5700U |
| Ryzen 7 5700U NootedRed 指南 | [链接](https://github.com/tonyreeldev/ryzen-5700u-hackintosh-graphics) |  | NootedRed 版本与设置实测 |
| b0009a | [链接](https://github.com/fk0u/hp-victus-15-amd-hackintosh) |  | OpenCore | Ryzen 5 5600H | NVIDIA GTX 1650 |
| For-ProDesk-600-G3-Mini | [链接](https://github.com/MaximilianoVorphal/OpenCore-Hackintosh-EFI-For-ProDesk-600-G3-Mini) |  | OpenCore | Intel HD Graphics |
| HP ProBook/EliteBook<br />ZBook 系列            | [链接](https://github.com/RehabMan/HP-ProBook-4x30s-DSDT-Patch) | [链接](https://www.tonymacx86.com/threads/guide-hp-probook-elitebook-zbook-using-clover-uefi-hotpatch.261719/) | 除 8x60W,8x70W 系列之外的机型，<br />二代 CPU 及之前的机型仅支持到 10.13.x |
| HP Envy Haswell J/K/Q/N<br />系列笔记本         | [链接](https://github.com/RehabMan/HP-Envy-DSDT-Patch)       | [链接](https://www.tonymacx86.com/threads/guide-hp-envy-haswell-series-j-k-q-n-using-clover-uefi.261724/) | 仅 4 代 envy 机型                                            |
| HP 14S-FQ1000NA                                 | [链接](https://github.com/vijinho/OpenCore-HP14S-FQ1000NA)   |                                                              | AMD Ryzen 5500U                                              |
| HP 15 BS661TX                                   | [链接](https://github.com/sortedcord/hp15bs661tx-hackintosh) |                                                              |                                                              |
| HP 15 D062TU                                    | [链接](https://github.com/khanhtran-cse/hp-15-d062tu-hackintosh) |                                                              |                                                              |
| HP 15 da0004tu                                  | [链接](https://github.com/Flashminat0/hp-15-da0004tu-notbook-big-sur-efi) |                                                              |                                                              |
| HP Zbook G1                                     | [链接](https://github.com/Thatisjigen/OC_Zbook-G1-Big-Sur)   |                                                              |                                                              |
| HP Zbook 15 G2                                  | [链接](https://github.com/cmc3svn/opencore-zbook-15-g2)      |                                                              |                                                              |
| HP 15G BR011TX                                  | [链接](https://github.com/SahilSonar/hackintosh-hp-15g-br011tx) |                                                              |                                                              |
| HP Laptop 14S-DQ1013TU                          |                                                              |                                                              |                                                              |
| HP Laptop 15-da0233ur                           | [链接](https://github.com/DmitriyyyyS/Hackintosh-HP-Laptop-15-da0233ur) |                                                              | i3-7020U                                                     |
| HP Notebook AY073TU                             | [链接](https://github.com/tueminh192/HP-AY073TU-Hackintosh)  |                                                              |                                                              |
| HP Notebook bp1xx                               | [链接](https://github.com/XcHeeZTeam/hackintosh)             |                                                              |                                                              |
| HP Notebook 15ac001tx                           | [链接](https://github.com/lehuutrung1412/Hackintosh-HP-Laptop) |                                                              |                                                              |
| HP 17 BY0062ST                                  | [链接](https://github.com/emilevirus/HP-BY00000-HACKINTOSH)  |                                                              |                                                              |
| HP Envy 13 ad024TU                              | [链接](https://github.com/Astrobr/HackintoshForEnvy13-ad0xx) |                                                              |                                                              |
| HP Envy 13 ad1xxx                               | [链接](https://github.com/ArisHub/Hackintosh_Envy13_10.13.6-10.14.4) | [链接](https://github.com/ArisHub/Hackintosh_Envy13_10.13.6/blob/master/README.md) | 惠普 envy13                                                  |
| HP Envy 13 model ah0002la                       | [链接](https://github.com/jomarnavarro/hp-envy-clover)       |                                                              |                                                              |
| HP Envy15 as109tu                               | [链接](https://github.com/TianNes/Hackintosh-Clover)         |                                                              |                                                              |
| HP Envy 15 as110tu                              | [链接](https://github.com/wing-ho/HP-AS110TU-Hackintosh)     |                                                              |                                                              |
| HP Envy x360 15-aq160sa                         |                                                              |                                                              |                                                              |
| HP ENVY x360 - 15-bp103tx                       | [链接](https://github.com/jay1060950003/HP_ENVY_OC)          |                                                              |                                                              |
| HP Envy DV6 7303ef                              |                                                              |                                                              |                                                              |
| HP Omen AX205                                   | [链接](https://github.com/donxp/HP-OMEN-AX205-HACKINTOSH)    |                                                              |                                                              |
| Hp Omen Ce020tx                                 | [链接](https://github.com/thanatath/hp-omen-ce020tx-mojave-osx) |                                                              |                                                              |
| HP Omen Laptop 15-ce0xx                         | [链接](https://github.com/t-shao/-Hackintosh-OMEN_by_HP_Laptop_15-ce0xx) |                                                              |                                                              |
| HP 250 G2                                       | [链接](https://github.com/MrPotatoBobx/hp250g2opencore)      |                                                              |                                                              |
| HP 250 G6                                       | [链接](https://github.com/snajdovski/HP-250-G6-Mojave-EFI) [链接](https://github.com/Baio1977/HP-250-G6-Kabylake) |                                                              |                                                              |
| HP 348 G5                                       | [链接](https://github.com/zsakvo/hp-348-g5-hackintosh)       |                                                              |                                                              |
| HP Probook 430 G3                               | [链接](https://github.com/mdraan1/HP-Probook-430-G3-macos)   | [链接](https://github.com/Human7900/macOS-HP-Probook-430-G3-Resources) |                                                              |
| HP Probook 430 G5                               |                                                              |                                                              |                                                              |
| HP ProBook 430 G6                               | [链接](https://github.com/YGQ8988/HP-ProBook430G6)           |                                                              | i5-8265U 已卸载内置镁光 nvme SSD(此硬盘不识别)               |
| HP ProBook 440 G2                               |                                                              |                                                              |                                                              |
| HP ProBook 440 G3                               | [链接](https://github.com/code0Artuh/EFI-Probook-440-G3)     |                                                              |                                                              |
| HP Probook 440 G6                               | [链接](https://github.com/fjh1997/HP_Probook_440_G6_hackintosh) |                                                              |                                                              |
| HP ProBook 440 G8 | [链接](https://github.com/prantopream420/HP-ProBook-440-G8-Hackintosh-Tahoe) | | i5-1135G7 / Iris Xe / Tahoe 26 / WhateverXe + AMFIAnchor / OC 1.0.9 |
| HP ProBook 440 G11 | [链接](https://github.com/Zmr27732-png/HP-ProBook-440-G11-Hackintosh) [链接](https://github.com/whynusn/hp-probook-440-g11-macos26-mtl) | | Core Ultra 5 125H / Meteor Lake / Tahoe 26.7.4 / HybridPM |
| HP ZBook 15 G1 | [链接](https://github.com/houyanwei/zbook15g1-hackintosh-guide) | | i5-4300M / HD 4600 + Quadro K1100M / Sequoia 15.8.4 / BCM94360HMB |
| HP Probook 450 G5                               | [链接](https://github.com/Flashminat0/hp-probook-450-g5-big-sur-opencore-efi-files) [链接](https://github.com/skippydream/HP-ProBook-450-G5-Kabylake-R) |                                                              |                                                              |
| HP ProBook 470 G1                               | [链接](https://github.com/mavethee/Hackintosh-OpenCore-HP-ProBook-470-G1) |                                                              |                                                              |
| HP ProBook 650 G1                               | [链接](https://github.com/Hologos/hackintosh-hp-probook-650-g1) |                                                              |                                                              |
| HP Elitebook 820 G3                             | [链接](https://github.com/Fenix46/efi_hp_820g3_monterey)     |                                                              |                                                              |
| HP Elitebook 830 G7                             | [链接](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) |                                                              |                                                              |
| HP Elitebook 840-G1                             | [链接](https://github.com/blint01/hackintosh-mojave-HP-840-G1) | [链接](https://github.com/blint01/hackintosh-mojave-HP-840-G1/blob/master/README.md) |                                                              |
| HP Elitebook 840 G2                             | [链接](https://github.com/AktasC/Hackintosh-Elitebook-840-G2-Broadwell) |                                                              |                                                              |
| HP EliteBook 840 G3                             | [链接](https://github.com/GGorAA/Hackintosh-840) [链接](https://github.com/Innoxious/hackintosh-hp-840-g3-intel-ac8260) [链接](https://github.com/justuche224/HP-EliteBook-840-G3-Hackintosh) |                                                              | Big Sur / Tahoe 26.7.5（IOAudioHDA + ECEnabler 修声卡蓝牙电池） |
| HP EliteBook 840 G4                             | [链接](https://github.com/XXCoreRangerX/Hackintosh-HP-EliteBook-840-G4) |                                                              |                                                              |
| HP EliteBook 840 G6                             | [链接](https://github.com/mahdose/Hackintosh-HP-EliteBook-840-G6) [链接](https://github.com/bangmujer/hp-elitebook-840-g6-hackintosh) |                                                              | macOS 26.4（IntelSSTDMIC 修内置麦克风 + HPQuantaUVCFix 修摄像头） |
| HP EliteBook 840 G7                             | [链接](https://github.com/pdff/Hackintosh-HP-Elitebook840G7) [链接](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) [链接](https://github.com/RumiDaNeko/HP-EliteBook-840-G7-Hackintosh-EFI) |                                                              |                                                              |
| HP EliteBook 850 G5                             | [链接](https://github.com/kinoute/Hack-HP-EliteBook-850-G5)  |                                                              |                                                              |
| HP EliteBook 850 G4 | [链接](https://github.com/Lost-Entrepreneur439/elitebook-850-g4-hackintosh) | | Ventura / OC |
| HP Elitebook 850 G7                             | [链接](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) |                                                              |                                                              |
| HP EliteBook Folio 9470m                        | [链接](https://github.com/hackintosh107/Hackintosh-OpenCore-HP-9470m-1366x768) [链接](https://github.com/hackintosh107/Hackintosh-OpenCore-HP-9470m-1600x900) |                                                              |                                                              |
| HP Elitebook 9480m                              | [链接](https://github.com/mrpapersonic/hp-eb-9480m-oc-efi)   |                                                              |                                                              |
| HP EliteBook Folio 1040 G3                      | [链接](https://github.com/meciu/HP-EliteBook-Folio-1040-G3-OpenCore) |                                                              |                                                              |
| HP EliteBook 1040 G4                            | [链接](https://github.com/AustinBoath/HP-EliteBook-1040-G4-Hackintosh) |                                                              |                                                              |
| HP prodesk 600g1-DM/800g1-DM                    | [链接](https://github.com/LomotHo/Hackintosh-600g1-DM-4670t) |                                                              |                                                              |
| HP Pavilion 14-al061nr                          | [链接](https://github.com/ipwndev/14-al061nr-hackintosh)     |                                                              |                                                              |
| HP Pavilion x360 14-dw1036tu | [链接](https://github.com/omsoni-codes/HP-Pavilion-x360-14dw1036tu-EFI) | | Xe-LP / Metal 2 / Tahoe + Sequoia |
| HP 14s-dq5xxx | [链接](https://github.com/AbyanDimas/HP-14s-dq5xxx-Hackintosh) | | i3-1215U / UHD 96EU / RTL8822CE / Sonoma 14.8.9 / OC 1.0.8（个人项目，不对外通用） |
| HP Pavilion 14-bf033tx                          | [链接](https://github.com/zo98/HP-Pavilion-14-bf033tx-efi)   |                                                              |                                                              |
| HP Pavilion 14-CE2072NL                         | [链接](https://github.com/1alessandro1/HP-Pavilion-CE2072NL-macOS/blob/main/README.md) |                                                              |                                                              |
| HP Pavilion Laptop 14-ce3xxx                    | [链接](https://github.com/MuziShaoxing/HP-Pavilion-Laptop-14-ce3xxx-1035G1) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| HP Pavilion 14-v011tx                           | [链接](https://github.com/PangeranWiguan/HP-Pavilion-14-v011tx-Opencore-EFI) |                                                              |                                                              |
| HP Pavilion 15an051dx                           | [链接](https://github.com/Marcowerjr/macOS-HP-Pavilion-15an051dx) |                                                              |                                                              |
| HP Pavilion 15 au028ur                          | [链接](https://github.com/Drovosek01/hackintosh_HP_Pavilion_15-au028ur_i5-6200U/blob/master/docs/ENG/README.md) |                                                              |                                                              |
| HP Pavilion 15 au067tx                          |                                                              |                                                              |                                                              |
| HP Pavilion15 AU157TX                           |                                                              |                                                              |                                                              |
| HP Pavilion15 au146TX                           | [链接](https://github.com/nabaonan/HP-Pavilion-au146tx-efi)  |                                                              |                                                              |
| HP Pavilion 15 au624tx                          | [链接](https://github.com/kumarayush2104/OC-Hackintosh)      |                                                              |                                                              |
| HP Pavillion 15 da0596                          | [链接](https://github.com/melkyfb/efi-hp-da0596)             |                                                              |                                                              |
| HP Pavilion 15G BR011TX                         | [链接](https://github.com/SahilSonar/hackintosh-hp-15g-br011tx) |                                                              |                                                              |
| HP Pavilion 15 cb008nt                          | [链接](https://github.com/dorukmacdo/Opencore-HP-Pavilion-15-cb008nt) |                                                              |                                                              |
| HP Pavilion 15-cc107nt                          | [链接](https://github.com/ufukynz/HP-Pavilion-15-CC107NT)    |                                                              |                                                              |
| HP Pavilion ce3034nl                            | [链接](https://github.com/Gaggu097/HP-pavillion-ce3034nl-EFI) |                                                              |                                                              |
| HP Pavillion ck069tx                            | [链接](https://github.com/Blizzard57/Hackintosh)             |                                                              |                                                              |
| HP Pavilion 15-cs0093ca                         |                                                              |                                                              |                                                              |
| HP Pavilion 15 cs1xxx                           | [链接](https://github.com/JaeSeoKim/HP-Pavilion-Laptop-15-cs1xxx-Hackintosh) |                                                              |                                                              |
| HP Pavilion 15-CS3005NT                         | [链接](https://github.com/hackintoshman/example-efi-for-HP-Pavilion-15-CS3005NT) |                                                              |                                                              |
| HP Pavilion 16 a000x                            | [链接](https://github.com/steve4655/EFI-for-HP-pavilion-gaming-16) |                                                              |                                                              |
| HP Pavilion 550                                 | [链接](https://github.com/Aster-the-Med-Stu/HP-Pavilion-550-Hackintosh) |                                                              |                                                              |
| Hp Spectre X360                                 | [链接](https://github.com/Just-maple/Hp-spectre-X360-hackintosh) |                                                              |                                                              |
| HP Spectre X360 15-bl112dx                      | [链接](https://github.com/WoadZS/HP-Spectre-X360-15-Hackintosh) |                                                              |                                                              |
| HP Spectre X360 13 late 2018                    | [链接](https://github.com/SeptemberHX/HP-Spectre-X360-13-late-2018-Hackintosh) |                                                              |                                                              |
| HP EliteDesk 800-G3-Mini                        | [链接](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W) | [链接](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W/blob/master/README.md) |                                                              |
| HP Zhan 66 AMD                                  | [链接](https://github.com/fangqiangfly/HP-ZHAN66-AMD-hackintosh) |                                                              | AMD Ryzen 7 3700U                                            |
| HP Zhan 66 Pro G1                               | [链接](https://github.com/A-Linz/Hackintosh-HP-Zhan-66-Pro-G1) [链接](https://github.com/RenAmamiya/HP-Zhan-66-Pro-G1) |                                                              |                                                              |
| HP Zhan 66 Pro 14 G5 | [链接](https://github.com/YangZhou91/hp-zhan66-g5-hackintosh) | | i5-1240P / Iris Xe 96EU / 主板 HP 8979 / Tahoe 26.7.3 / 内置 SSD 启动实测（OC 公开版 EFI 待 U 盘启动测试） |
| HP ZHAN 66 PRO 14 G2                            | [链接](https://github.com/peihexian/HP-ZHAN-66-Pro-14-G2)    |                                                              |                                                              |
| HP ZHAN99 zbook 15v g5                          | [链接](https://github.com/rote66/Hackintosh_HP_ZBOOK15VG5)   |                                                              |                                                              |
| HP ZHAN99 WorkStation G1                        | [链接](https://github.com/MacsedProtoss/hackintosh)          |                                                              |                                                              |
| HP-EliteDesk-800-G2-TWR | [链接](https://github.com/steveologic/HP-EliteDesk-800-G2-TWR-OpenCore) |  | OpenCore | i5-6500 |
| HP-S01-i7-10700-B460-Sonoma | [链接](https://github.com/licat233/HP-S01-i7-10700-B460-Sonoma-EFI) |  | OpenCore | i7-10700 | Intel UHD Graphics |
| zbookpowerg7 | [链接](https://github.com/MYunFeiYang/zbookpowerg7) |  | OpenCore |
| L8821C | [链接](https://github.com/arifianilhamnrr/opencore-infinix-bl51a5) |  | OpenCore | Ryzen 7 5825U |
| HP-ProDesk-600-G4-SFF-9500T | [链接](https://github.com/deku772/HP-ProDesk-600-G4-SFF-9500T-OpenCore) |  | OpenCore | i5-9500T |
| x360-15 | [链接](https://github.com/ElectricRamen1/HP-Envy-Hackintosh) |  |  |
| HP-ProDesk-400-G5-SFF | [链接](https://github.com/Sanqing678/HP-ProDesk-400-G5-SFF-Hackintosh) |  | OpenCore | i3-8100 | Intel UHD Graphics |
| HP-Elite-X2-1012-G2 | [链接](https://github.com/Sanqing678/HP-Elite-X2-1012-G2-Hackintosh) |  | OpenCore | i5-7200U | Intel HD Graphics |
| PANASONIC-CFLV8-1T | [链接](https://github.com/Sanqing678/PANASONIC-CFLV8-1T-Hackintosh) |  | OpenCore | i5-8365U | Intel UHD Graphics |
| Panasonic Let's Note CF-SV9 | [链接](https://github.com/BA4RQZ/Panasonic-CF-SV9-Hackintosh-EFI) [链接](https://github.com/Jerrytyhuang/panasonic-cfsv9-hackintosh) [链接](https://github.com/Audrey-cn/cf-sv9-hackintosh) | | Comet Lake-U62 / macOS Ventura 13.7.8 / CflCdClkFix.kext / 冷启动 675MHz HDMI + 原生 VGA/CRT 修复<br />Jerrytyhuang：Sequoia 15.8.3 / AX201 / 离线安装包<br />Audrey-cn：i5-10310U / Sonoma 14.7.7 + Sequoia 15.6 双版本 |
| Ideapad-330 for-Tahoe | [链接](https://github.com/lucmsilva651/Ideapad-330-Hackintosh-EFI-for-Tahoe) |  |  |
| ryzen-7-5700u | [链接](https://github.com/pietrovieira/hackintosh-ryzen-7-5700u-opencore-efi) |  | OpenCore | Ryzen 7 5700U | AMD Radeon Radeon Vega |
| HP-DV6 | [链接](https://github.com/hackintosh-user/HP-DV6-EFI) |  | OpenCore |
| Lenovo ThinkPad L14 | [链接](https://github.com/Lucas-Souza-Barbosa-da-Silva/ThinkPad-L14-Gen-1-AMD-Hackintosh-EFI) |  | OpenCore | Ryzen 5 PRO |
| 暗影精灵 5 dc1010nr                             | [链接](https://github.com/hibobmaster/HP-15-dc1010nr-hackintosh) | [链接](https://blog.hibobmaster.com/hp-15-dc1010nr-hackintosh/) |                                                              |
| 暗影精灵 4 i5-8300H GTX1050Ti                   | [链接](https://github.com/sunmousn/OMEN-by-HP-Laptop-15-dc0xxx) | [链接](https://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1832126) | 15-DC0xxx                                                    |
| 暗影精灵 2                                      | [链接](https://github.com/Arecall/-Mac-os)                   |                                                              |                                                              |
| 惠普暗影精灵 2 15-ax015TX                       | [链接](https://github.com/a13134455667/HP-15-ax015TX-MAC10.15.4-OC-EFI) |                                                              | OpenCore 0.6.0 / Big Sur                                     |
| 暗影精灵 II 代 Pro <br />HP OMEN 15-ax214TX     | [链接](https://github.com/ZGGSONG/HP-OMEN-15-ax214TX-Hackintosh) |                                                              |                                                              |
| 暗影精灵 2 Pro HP OMEN 15-ax225TX               | [链接](https://github.com/Cruii/HP-OMEN-15-ax225TX) [链接](https://github.com/XStar-Dev/HP_OMEN-2Pro_Hackintosh)<br />[链接](https://github.com/sve1r/OMEN-By-HP-15-ax225TX-Hackintosh-EFI) |                                                              |                                                              |
| 暗影精灵 2 Pro HP OMEN 15-ax218TX               | [链接](https://github.com/liyafe1997/hackintosh-hp-omen-15-2017-EFI) |                                                              | 基于Clover 5151，自用macOS 13 Ventura<br>能往下兼容到10.15甚至更低<br>理论上HP暗影2Pro系列各细分型号通用<br>（ax225TX/218TX/214TX等等） |
| 惠普光影精灵 3(HP Pavilion 15-cb0xx)            | [链接](https://github.com/zty199/HP_Pavilion_15-cb073tx_Hackintosh) |                                                              | 希望能继续维护                                               |
| 暗影精灵 I (惠普 PAVILION Gaming NB 15-ak039TX) | [链接](https://github.com/lgs3137/PAVILION_Gaming_NB-macOS)  |                                                              | 除了独显、Intel 无线网卡，其他功能模块正常(包括 HDMI 视频)   |
| HP Pavillion Gaming Laptop 15-cx0xxx            | [链接](https://github.com/mechtifs/hackintosh-clover-hp-pavillion-15-cx0xxx) |                                                              | 惠普光影精灵 4                                               |
| HP PAVILION Gaming NB 15-cx0172tx               | [链接](https://github.com/ExodazTH/Opencore-on-HP-Pavilion-Gaming-15-cx0172tx) [链接](https://github.com/ExodazTH/Hackintosh-on-HP-Pavilion-Gaming-15-cx0172tx) |                                                              | non-working:GPU(Nvidia 1050TI/GTX)/WiFi( Intel® Wireless-AC 9560 802.11b/g/n/ac) |
| 惠普光影精灵 5                                  | [链接](https://github.com/Tonymiugrey/Garden-by-miugrey) [链接](https://github.com/hibobmaster/HP-15-dc1010nr-hackintosh) |                                                              | 内含 PM981 的补丁                                            |
| HP Omen 15 DC                                   | [链接](https://github.com/kirainmoe/hp-omen15-dc-macos)      |                                                              | 暗影精灵 4 GTX1060 144Hz 版，由于物理屏蔽核显，只能安装 10.13.6 |
| HP Omen 15 dc0003la                             | [链接](https://github.com/rocadavel/HPOmenDC0003LAHackintoshCatalinaOpenCore) |                                                              |                                                              |
| HP Elite X2 G4 平板                             | [链接](https://github.com/lulujyc/EliteX2G4-OpenCore)        |                                                              |                                                              |
| HP合集                                          | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/HP) |                                                              |                                                              |
| HP-Pavilion-Gaming-15-cx0xxx | [链接](https://github.com/ititrica/HP-Pavilion-Gaming-15-cx0xxx-Hackintosh) |  | OpenCore | i5-8300H | NVIDIA GTX 1050 |
| HP ProBook 450 G7 | [链接](https://github.com/AntonioR-dev/HP-ProBook-450-G7-Hackintosh) | | i5-10210U / macOS Tahoe / OpenCore |
| HP 14-em0021la | [链接](https://github.com/HarveyYasuo/hp-14-em0021la-sequoia) | | Ryzen 5 7520U (Mendocino) / Radeon 610M / Sequoia 15.8.3 / OC 1.0.8 |
| HP Pavilion 15-eh3174nw | [链接](https://github.com/csoftware-arigpt/Hackintosh-HP-Pavilion-15-eh-3174nw) | | Ryzen 7 7730U (Barcelo-R) / Vega / Sequoia 15.8.2 |
| HP EliteBook 630 G9 日版 | [链接](https://github.com/hchyhchyxh/HP-EliteBook-630-G9-Hackintosh) | | i5-1235U / UHD 4628 / OC 1.0.8 / Tahoe 26.7.3 / MacBookPro16,2 |
| HP EliteBook x360 1040 G7 | [链接](https://github.com/Starford06/HP-EliteBook-1040-G7-Hackintosh) | | Sonoma 14.8.9 / AX201 / AirDrop+Continuity / OC 1.0.8 |
| HP 战 66 Pro 14 G4 | [链接](https://github.com/lf-deng/HP-ZHAN66-G4-Hackintosh-Tahoe) | | i5-1135G7 / Iris Xe 8086:9A49 / WhateverXe 0.9.0 + WhateverXe Graphics 0.4.6 + eDP 补丁 / Tahoe 26.7.4 / MacBookPro16,2（内屏发白）|
| HP Pavilion x360 14-dh1xxx | [链接](https://github.com/dulithdivisekara/hp-pavilion-x360-14-dh1xxx-opencore-efi) | | i5-10210U / Ventura 13.7.8 / OC 1.0.8 / Ubuntu 双系统 |
| HP Pavilion dv5-1170el | [链接](https://github.com/matti157/osx-snow-leopard-on-hp-DV5) | | Snow Leopard 10.6.8 / Intel 5100 Wi-Fi / JMicron SD / Clover 传统引导（安装盘偶发崩溃需重启） |
| Compaq Presario CQ42-160TU | [链接](https://github.com/bruhmeme1234/Compaq-Presario-CQ42-160TU-Hackintosh) | | i7 M 620（Arrandale）/ Iron Lake 无 Metal / 4+4GB DDR3 1066 / AR5B95 / ALC270 alcid=3 / RTL8103E / 外接 VGA·HDMI 不可用 |
| HP 14（Meteor Lake） | [链接](https://github.com/Sujith-datta/HP-14-Meteor-Lake-Hackintosh) | | Core Ultra 7 155H / Intel Arc 核显 / Tahoe 26.7.5 桌面可达（无硬件加速，实验记录） |

### Huawei 华为

| 机型名称                 | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| HUAWEI MateBook D14 | [链接](https://github.com/HandsomeYDZ/HUAWEI-Matebook-D14-2020-Hackintosh-EFI) |  | OpenCore | i7-10510U |
| HUAWEI MateBook D14 2024 | [链接](https://github.com/threefours/Hackintosh-Huawei-MateBook-D14-2024-Tahoe) | | i5-13420H / UHD A7A8 / AX201 / SN6140 声卡 / Tahoe 26.7.1 / OC 1.0.8 |
| HUAWEI MateBook 14 2019 | [链接](https://github.com/withxat/Matebook-14-2019-Hackintosh) | | OpenCore |
| HUAWEI MateBook D15 (2020) | [链接](https://github.com/1769588795/huawei-matebook-d15-hackintosh-tahoe-efi) | | i5-10210U / Comet Lake / Tahoe |
| HUAWEI MateBook D16 | [链接](https://github.com/akiffurkan/Huawei-MateBook-D16-Hackintosh-Guide) [链接](https://github.com/0DNANCY/MateBook-D16-Hackintosh) | | i9-13900H / Raptor Lake |
| HUAWEI MateBook D16 2024 | [链接](https://github.com/HayaraLV/Huawei-MateBook-D16-2024-Hackintosh) | | i5-13420H / UHD 48EU / AX211 / Conexant+Intel SST 声卡 / Tahoe 26.7.1 / OC 1.0.8 / MacBookPro16,2 |
| HUAWEI MateBook D16 2024 (MCLF-XX) | [链接](https://github.com/simplemusic-repo/Hackintosh---Matebook-D16-2024) [链接](https://github.com/alessandroamodei90-code/Hackintosh-Tahoe-Matebook-D16-2024) [链接](https://github.com/Miemdert/hackintosh-Huawei-MateBook-D16-2024) [链接](https://github.com/alessandroamodei90-code/PercentualeReale) [链接](https://github.com/alessandroamodei90-code/SogliaBatteria) | | i5-12450H / UHD 46A3 伪装 9A49 / NootedGreen 真 Metal / Tahoe 26.7.1（仅此版本）/ 16GB 板载 LPDDR5 |
| MateStation B520 | [链接](https://github.com/Sanqing678/Huawei-MateStation-B520-Hackintosh) |  | OpenCore | i7-10700 | AMD Radeon RX 6750 |
| 华为 Matebook X Pro 2020 | [链接](https://github.com/RepoWeaver/MateBook-X-Pro-2020-OpenCore) |                                                              |                                                              |
| 华为 Matebook X Pro 2019 | [链接](https://github.com/laozhiang/MateBook_X_Pro_2019-Hackintosh) | [链接](https://github.com/laozhiang/MateBook_X_Pro_2019-Hackintosh) | 华为 Matebook X Pro 2019                                     |
| 华为 Matebook X Pro      | [链接](https://github.com/gnodipac886/MatebookXPro-hackintosh) [链接](https://github.com/profzei/Matebook-X-Pro-2018) | [链接](https://github.com/gnodipac886/MatebookXPro-hackintosh/blob/master/README-CN.md) | 华为 Matebook X Pro 2018                                     |
| 华为 Matebook X          | [链接](https://github.com/4323770/Hackintosh-For-Matebook-X) |                                                              |                                                              |
| 华为 Matebook 13         | [链接](https://github.com/Edoardo001/Matebook-13-Hackintosh) [链接](https://github.com/ske1996/matebook-13-2019-oc-efi) |                                                              |                                                              |
| 华为 Matebook 14         | [链接](https://github.com/frezs/MateBook14-Hackintosh)       |                                                              |                                                              |
| 华为 Matebook D          | [链接](https://github.com/MOJUNSHOU/MateBooK-D) [链接](https://github.com/Zero-zer0/Matebook_D_2018_Hackintosh_OpenCore) |                                                              | 华为 MateBook D2018 i5-8250U 15.6 寸<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Huawei Matebook D14 AMD (2020) | [链接](https://github.com/herrnst/HuaweiMatebookD14AMD-OpenCore) | | AMD Ryzen 5 3500U |
| 荣耀 Magicbook           | [链接](https://github.com/hjmmc/Honor-Magicbook) [链接](https://github.com/buseQ/magicbook-hackintosh-opencore-i7-8550u) | [链接](https://github.com/hjmmc/Honor-Magicbook/blob/master/README_CN.md) | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| 荣耀 Magicbook-Pro-16.1  | [链接](https://github.com/GatesYang/Magicbook-Pro-16.1-Hackintosh) |                                                              |                                                              |
| 华为 Matebook 14 2020 款 | [链接](https://github.com/Zero-zer0/Matebook_13_14_2020_Hackintosh_OpenCore) |                                                              | 华为 Matebook 13 / 14 2020 十代 通用                         |
| 荣耀 Magicbook Pro 2020 R7-4800H| [链接](https://github.com/Pinghigh/Magicbook-Pro-2020-R7-4800H-Hackintosh) |                                                              | 荣耀 Magicbook Pro 2020 R7-4800H (aka. HLYL-WXX9)   |
| Huawei MateBook E 2022 (DRC-WXX) | [链接](https://github.com/Huajidows/DRC-WXX-Hackintosh) [链接](https://github.com/czx666d/HUAWEI-MateBook-E-2022-Hackintosh) | | i5-1130G7 / Iris Xe 9A40 / Tahoe 26.7.3 / 双路 MIPI DSI OLED + 外接 2K120 HBR3 |
| Huawei MateBook E 2023 (DRR-WXX) | [链接](https://github.com/yuanshuai2017/Huawei-MateBook-E-2023-Hackintosh) | | i7-1260U / Iris Xe 46AA / 16GB 5200MHz / 12.6" 2560×1600 MIPI DSI OLED / WhateverXe 0.8.7 + AMFIAnchor 0.1.2 / ForbiddenItlwm / S0ixStandby 0.10.14 / MateBookE2023Fix 1.8.6 等自研 kext / OC 1.0.8 / Tahoe 26.7.1（25G241）/ MacBookPro16,2 |
| Huawei MateBook 14 2024 (FLMH-XX) | [链接](https://github.com/blackrion/hackintosh-matebook14-tahoe) | | Core Ultra 5 125H / Arc Xe-LPG 7D55 / 288
| Huawei MateBook 14 2024 (FLMH-XX) | [链接](https://github.com/blackrion/hackintosh-matebook14-tahoe) [链接](https://github.com/blackrion/matebook-hackintosh) | | Core Ultra 5 125H / Arc Xe-LPG 7D55 / 2880x1920 OLED / Tahoe 26.7.3 双系统 |
| Huawei MateBook 14s 2023 (i9-13900H) | [链接](https://github.com/yhao1029/MateBook14s-Hackintosh) | | i9-13900H / Iris Xe A7A0 / AX211 / Tahoe 26.7.3 / S0i2 睡眠 |
| Huawei MateBook 16s 2023 (CurieG) | [链接](https://github.com/guojunwh/Huawei-MateBook-16s-2023-Hackintosh) | | i9-13900H / Iris Xe A7A0 / S0ix DC9 待机 / Tahoe 26.7.3 |
| Huawei MateBook X Pro 2021 (MACHD-WFE9Q) | [链接](https://github.com/MoeOxygen/MACHD-WFE9Q-Sequoia) | | i7-1165G7 / Iris Xe 96EU / Sequoia 15.8.3 / OC 1.0.9 |
| 荣耀 MagicBook Art 14 2025 | [链接](https://github.com/change-48/HONOR-MagicBook-Art-14-2025-Hackintosh) | | Ultra 7 255H / Arc 140T / 3120x2080 OLED / SMBIOS MacBookPro16,2 / Tahoe 26.7.3 |
| 荣耀 MagicBook Pro 14 2026 | [链接](https://github.com/LeiShens1/HONOR-MagicBook-Pro14-2026-Hackintosh) | | Core Ultra 5 338H / Sequoia 15.8.3 |
| 荣耀 MagicBook Pro 14 2025 (FMB-P) | [链接](https://github.com/ChinaBingJiang/HONOR-MagicBook-Pro-14-2025-Hackintosh) | | Core Ultra 5 225H / Arc 130T / 3120×2080 OLED 120Hz / Tahoe 26.7.5 / OC 1.0.8 / MacBookPro16,2 |

### Lenovo 联想

| 机型名称                           | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Lenovo XiaoXin Pro 16 IHU 2021 (82L9) | [链接](https://github.com/iUrsa/OC-EFI-for-XiaoXin-Pro-16IHU-2021) | | i5-11300H / Iris Xe 9A49 / WhateverXe 0.8.6 / ALC257 / AX201 / OC 1.0.8 / MacBookPro16,2 |
| Lenovo Legion 5 15ARH7H (82RD) | [链接](https://github.com/Ce1lo/Lenovo-Legion-5-15ARH7H-Hackintosh) | | Ryzen 5 6600H / RTX 3060 Laptop 6GB Metal 4 (NVDriver) + Radeon 660M (Radeonized) 双 GPU 切换 / Tahoe 26.7.4 / S0ix D3cold / 原生 PWM 亮度 / AX210 AWDL / [LegionToolkit-macOS](https://github.com/Ce1lo/LegionToolkit-macOS) |
| I2000 | [链接](https://github.com/runofftheearth/lenovo-xiaoxinI2000-hackintosh-Catalina) |  | i7-5500U |
| i510210u | [链接](https://github.com/unknxwnwxrld/Thinkpad-e15-i510210u-hackintosh) |  | i510210u |
| Lenovo B50-80 80EW | [链接](https://github.com/moneaalhad/LenovoB50.80_Hackintosh) |  |  |
| Lenovo Lecoo Pro 14 2025 (N155A) | [链接](https://github.com/iicto/Lecoo-N155A-2025-AMD-Hackintosh) | | AMD Ryzen 7 H 255 / Radeon 780M / macOS Tahoe 26.6.2 / OC 1.0.8 |
| Lenovo ThinkPad B490 | [链接](https://github.com/sardax40-debug/Lenovo-B490-Hackintosh-Sonoma-NWL) | | Sonoma / Wi-Fi 白名单移除 |
| Lenovo IdeaPad 3 15ITL6 | [链接](https://github.com/mor3a/Lenovo-IdeaPad-3-15ITL6-Hackintosh-EFI) | | i5-1135G7 / WhateverXe 0.8.3 / ForbiddenItlwm / Tahoe 26.7.1 |
| Lenovo 82NC | [链接](https://github.com/ayuanStear/Lenovo-82NC-Hackintosh) | | i5-11320H / Sequoia 15 / OC 1.0.8 / 16GB / PC711 NVMe |
| Lenovo XiaoXin Pro 14 AHP9 | [链接](https://github.com/YYY887/Lenovo-Xiaoxin-Pro14-AHP9-Hackintosh) | | Ryzen 7 8745H / Radeon 780M / Tahoe 26.7.2 / OC |
| Lenovo XiaoXin Pro 16 IAH7 (82SK) | [链接](https://github.com/mjia948-boop/Lenovo-82SK-Hackintosh) | | i9-12900H / Iris Xe / WhateverXe 修复补丁 + 调频插件 |
| Lenovo XiaoXin 16 Pro GT 2025 | [链接](https://github.com/zzask77/xiaoxin16pro-gt-2025-hackintosh-macos-tahoe) | | Core Ultra 5 225H / Tahoe 26.7.4 / CPUFriend |
| Lenovo ZHAOYANG E43A | [链接](https://github.com/Emilelu/Hackintosh-EFI-Lenovo-ZHAOYANG-E43A) | | Core 2 Duo T4500 / GT218 / OpenDuet + OC 1.0.8 / Lion–El Capitan 多系统 |
| Lenovo ThinkBook 14 G7+ IAH (21TK) | [链接](https://github.com/Fromnowon/ThinkBook-14-G7-IAH-Hackintosh) | | Ultra 9 285H / Arc 140T / 3072×1920 120Hz / Tahoe（源码栈，无预编译 EFI） |
| Lenovo ThinkBook 14 G7+ IAH (Core Ultra 5 225H) | [链接](https://github.com/SorasakiHinaHusband/ThinkBook-14-G7-IAH-225H-Hackintosh) | | Core Ultra 5 225H / Arc 130T / 3K 120Hz / Tahoe 26.0 / OC 1.0.8（WTLIntelGfx XeGfx+XeMTLDriver，SMBIOS 已脱敏） |
| Lenovo ThinkBook 16 G8 IRL (21SH) | [链接](https://github.com/ayushshukla8920/ThinkBook-16-G8-IRL-Hackintosh) | | Core 5 210H / Xe A7AB / Intel CNVi 51F1 / ALC257 layout 11 / WhateverXe + WhateverXe Graphics / AirportItlwm 2.4.0-alpha / Sequoia 15.8.4 / MacBookPro16,2 |
| Lenovo ThinkBook 14 G4 +IAP (21A0) | [链接](https://github.com/Orange-11126/ThinkBook-14-G4-IAP-Hackintosh-EFI) | | i5-1235U Alder Lake / Iris Xe / WhateverXe + AppleALC + SimpleHDA / MT7921 AirportMtkWlan / OC / MacBookPro16,2（三码已清空，USB 表与 SSDT 机型定制） |
| Lenovo ThinkBook 14 G6 IRL (21KG) | [链接](https://github.com/yeyoudev/ThinkBook14-G6-IRL-Hackintosh-Tahoe) | | i5-13500H / Iris Xe A7A0 1536MB（Metal 2） / RTL8852BE（AirPort_RTW89 0.8.0） / ALC257 SimpleHDA shdaid=101 / WhateverXe 0.9.0 + AMFIAnchor 0.1.2 / OC 1.0.8 / Tahoe 26.7.4 / MacBookPro16,2 |
| Lenovo ThinkBook 14+ 2025 锐龙版 (21VR) | [链接](https://github.com/lcy0828/ThinkBook-14p-2025-Ryzen-Hackintosh-EFI) | | Ryzen 7 H 255 / Radeon 780M / 3072×1920 120Hz / Tahoe 26.7.4 / OC 1.0.8（双屏 120Hz，config.plist 已脱敏） |
| Lenovo ThinkBook 16p Gen 6 ADR (21U1) | [链接](https://github.com/Haakka/ThinkBook-16p-Gen6-Hackintosh-EFI) | | Ryzen 9 9955HX + RTX 5060（NullMoth Metal 3） / MT7925 WTLWireless 0.15.5 / ALC287 layout 18 / ThinkBookFan.kext + ThinkBookControl / Sequoia 15.8.3 / MacPro7,1 |
| Lenovo IdeaPad L340-15API | [链接](https://github.com/BlackPantherSL/Lenovo-Ideapad-L340-Ryzen-7-Hackintosh-OpenCore-EFI) | | Ryzen 7 3700U / Vega 10 (NootedRed) / Sonoma |
| Lenovo IdeaPad Gaming 3i 15IMH05 (82CG) | [链接](https://github.com/thallesgsrv/Lenovo-IdeaPad-Gaming-3i-Hackintosh) | | OC 1.0.8 / Ventura + Sonoma（实验性） |
| ThinkPad X1 Carbon Gen 9 (2021, 20XWA004CD) | [链接](https://github.com/MaoRM93/ThinkPad-X1Carbon-Gen9-2021-HackintoshEFI) [链接](https://github.com/kreitab2812/ThinkPad-X1-Carbon-Gen9-Hackintosh) | | i7-1165G7 / 4K eDP / AX201 / ForbiddenItlwm AirDrop / Tahoe 26.7.3 |
| ThinkPad X1 Carbon Gen 11 (Raptor Lake-U) | [链接](https://github.com/dssoftx/Hackintosh-X1Carbon-G11-IrisXe-Tahoe) | | i7-1355U / Iris Xe Metal / Tahoe 26.7.1 |
| Lenovo Y7000P IRH8 (82YA) | [链接](https://github.com/GoAlvin/Lenovo-Y7000P-IRH8-Tahoe-EFI) [链接](https://github.com/lishan85/legion-y7000p-irh8-macos-tahoe) | | i7-13700H + RTX 4060 / Metal 4 / Tahoe（实验性） |
| Lenovo LOQ 15IAX9 (83GS) | [链接](https://github.com/NumanLUAU/LOQ-15IAX9-Hackintosh) [链接](https://github.com/peter14l/Lenovo-LOQ-15IRX9-OpenCore-EFI) [链接](https://github.com/hpahm/loq-15iax9-hackintosh) [链接](https://github.com/qivarnq3g/lenovo-loq-15iax9-hackintosh) | | i5-12450HX + RTX 2050 / Tahoe + Sequoia / OC 1.0.8 |
| Lenovo Flex 15                     | [链接](https://github.com/aytic/Lenovo-Flex-15-Hackintosh)   | [链接](https://github.com/aytic/Lenovo-Flex-15-Hackintosh/blob/master/README.md) | Lenovo Flex 15                                               |
| Lenovo Ideapad S145-15IWL          | [链接](https://github.com/boffik/LenovoS145-15IWL_OpenCore) [链接](https://github.com/Ninjacornix/Lenovo-S145-15IWL-Big-sur-OC-EFI) |                                                              |                                                              |
| Lenovo Ideapad S540 | [链接](https://github.com/ConradZn/Lenovo-Ideapad-S540-OpenCore-EFI) |  | OpenCore |
| lenovo ideapad slim | [链接](https://github.com/vivaloscarpinchos2001-jpg/EFI-HACKINTOSH-LENOVOIDEAPADSLIM3-15ABR8-RYZEN-7-5825U-works-with-sonoma-sequoia-and-more-not-tahoe-) |  | ryzen 7 5825U |
| Lenovo ideapad 3 14iil05           | [链接](https://github.com/DagerDW/Lenovo-ideapad-3-14iil05-Hackintosh) |                                                              | i5-1035G4 Ice Lake-U                                         |
| Lenovo V15 G3 IAP | [链接](https://github.com/mjeq1/hackintosh-lenovo-v15-g3-iap) | | i5-1235U / Iris Xe 1536MB（WhateverXe）/ Tahoe 26.7.5 / OC（配置记录，附件含 EFI） |
| Lenovo IdeaPad 3 15ALC6 | [链接](https://github.com/mariolandossa/hackintosh_EFI) | | AMD Ryzen 7 5700U |
| Lenovo IdeaPad 3 Gaming 15ACH6 | [链接](https://github.com/GitNell/Lenovo-IdeaPad-3-15ACH6-Hackintosh) | | AMD Ryzen / Tahoe |
| Lenovo IdeaPad 3 15IIL05 (81WE) | [链接](https://github.com/emiliano-webpages-bit/lenovo-ideapad-3-15iil05-hackintosh-tahoe) | | i7-1065G7 / Iris Plus G7 / ALC230 / AX201 ForbiddenItlwm / Tahoe 26.7.4（SIP 全开，cursor-fix + 摄像头修复） |
| Lenovo Legion R7000 2020 / Legion 5 15ARH05 | [链接](https://github.com/Emilelu/Hackintosh-EFI-Lenovo-Legion-R7000-2020-Legion5-15ARH05-Ryzen-7-4800H) [链接](https://github.com/Emilelu/Hackintosh-EFI-Legion5-15ARH05-R7000-2020) | | Ryzen 7 4800H / GTX 1650 独显直连（Sequoia + Tahoe，OC 1.0.9 dev，ForbiddenItlwm AWDL） |
| Lenovo IdeaPad Flex 5 14ITL05 | [链接](https://github.com/nerdjb/lenovo-flex5-14itl05-tahoe) [链接](https://github.com/nerdjb/opencore-flex5-14itl05) [链接](https://github.com/nerdjb/lenovo-flex5-hackintosh) | | i5-1135G7 / Iris Xe 80EU / Tahoe |
| Lenovo Yoga 920 (80Y7) | [链接](https://github.com/isaacmateosv/OpenCoreTahoe26.7.3Lenovo80y7) | | Tahoe 26.7.3 / 触屏 / 自动旋转 |
| Lenovo Yoga 14s 2021 AMD | [链接](https://github.com/iicto/Lenovo-Yoga-14s-2021-AMD-Hackintosh) | | Ryzen 7 4800H / Sequoia 增强套件 |
| Lenovo Yoga Pro 14s IRH8 (82Y7) | [链接](https://github.com/Lanye-z/Yoga-Pro-14s-IRH8-Hackintosh) | | i9-13900H / Iris Xe (WhateverXe) / Tahoe |
| Lenovo IdeaPad 100-15IBY | [链接](https://github.com/BugsMover/Hackintosh_IdeaPad-100-15IBY) | |  |
| Lenovo IdeaPad 300-15ISK           | [链接](https://github.com/reaink/lenovo-ideapad-300-15isk-hackintosh)         | [链接](https://github.com/reaink/lenovo-ideapad-300-15isk-hackintosh) |                                                              |
| Lenovo Ideapad 310-14IKB           | [链接](https://github.com/29satnam/LenovoHackintosh)         | [链接](https://github.com/29satnam/LenovoHackintosh/blob/master/README.md) |                                                              |
| Lenovo Ideapad 320-14IKB           | [链接](https://github.com/Ab2774/Lenovo-IdeaPad-320-14-IKB-Hackintosh)         | [链接](https://github.com/Ab2774/Lenovo-IdeaPad-320-14-IKB-Hackintosh/blob/master/README.md) |                                                              |
| Lenovo Ideapad 330-15ICH           | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/LENOVO/Lenovo%20ideapad%20330-15ICH%20-%20i5%208300H%20-%20GTX%201050) |                                                              |                                                              |
| Lenovo Ideapad 330-15IKB | [链接](https://github.com/AleIonica-txt/ideapad-330-hackintosh) | | i7-8550U / UHD 620 / QCA9377 原卡可用 / Sonoma 14.8.10 / OC 1.0.8 |
| Lenovo Ideapad 320-15ISK           | [链接](https://github.com/gajjartejas/Lenovo-Ideapad-320-15ISK-Laptop-Hackintosh) |                                                              |                                                              |
| Lenovo IdeaPad 320S 14IKB          | [链接](https://github.com/quocanh1204/EFI-320s)              |                                                              |                                                              |
| Lenovo IdeaPad 320-14 IKB | [链接](https://github.com/Budhycc/Lenovo-IdeaPad-320-14-IKB-Hackintosh) | | i7-7567U (Kaby Lake) / HD 620 (WhateverGreen + device-id spoof) / Ventura（双系统） |
| Lenovo Ideapad 320-14ISK           | [链接](https://github.com/dickymuliafiqri/Lenovo-Ideapad-320-14ISK-Hackintosh) |                                                              |                                                              |
| Lenovo Ideapad 330s-14IKB          | [链接](https://github.com/chrisru26/LenovoIdeapad330s-14ikb-Hackintosh) |                                                              |                                                              |
| Lenovo Ideapad S340                | [链接](https://github.com/4mitabh/Ideapad_S340) [链接](https://github.com/IvanAleksandrov94/Lenovo-s340-Big-Sur-OpenCore-i5-8265u) |                                                              |                                                              |
| Lenovo Ideapad s340 14api | [链接](https://github.com/ho1yspirt/ideapad-s340-14api-hackintosh) | | AMD  Ryzen 5 3500U |
| Lenovo Ideapad 510-15IKB           | [链接](https://github.com/trgcyln/Lenovo-Hackintosh)         |                                                              |                                                              |
| Lenovo Ideapad S540 14IWL          | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/LENOVO/Ideapad%20S540%2014IWL) |                                                              |                                                              |
| Lenovo Ideapad 700-15ISK           | [链接](https://github.com/athlonreg/Lenovo-XiaoXin700-15ISK) | [链接](https://github.com/athlonreg/Lenovo-XiaoXin700-15ISK/blob/master/README.md) | Lenovo-XiaoXin700-15ISK                                      |
| Lenovo Ideapad 720s 13IKB          | [链接](https://github.com/xiaominglei001/ideapad-720s-13IKB) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Lenovo IdeaPad Gaming 3i           | [链接](https://github.com/dragons3232/Lenovo-gaming-3-10750h-hackintosh-EFI) |                                                              | i7-10750h                                                    |
| Lenovo IdeaPad Flex 3-1580         |                                                              |                                                              |                                                              |
| Lenovo Ideapad Flex 5 14IIL05 | [链接](https://github.com/Micael106/Lenovo-Ideapad-Flex-5-14IIL05) | | |
| Lenovo G40-70M                     | [链接](https://github.com/jinmu333/Lenovo_G40_70M_EFI)       |                                                              |                                                              |
| Lenovo G40-80                      | [链接](https://github.com/lucasrobaert/efi-lenovo-g40-80-big-sur) |                                                              |                                                              |
| Lenovo G400                        | [链接](https://github.com/autersu/Lenovo_G400_EFI)           |                                                              |                                                              |
| Lenovo G480                        |                                                              |                                                              |                                                              |
| Lenovo G50-80                      | [链接](https://github.com/upupming/Lenovo-G50-80-Clover)     |                                                              |                                                              |
| Lenovo G510                        | [链接](https://github.com/Z39/G510-OS-X-Clover-Hotpatch)     |                                                              | 感谢：[39 军小兵张](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo G580 | [链接](https://github.com/TECHNIKVERBOT/Lenovo-G580-OpenCore) | |  |
| Lenovo-ThinkBook-15-IIL | [链接](https://github.com/mumingluan/Lenovo-ThinkBook-15-IIL-OpenCore) |  | OpenCore |
| Lenovo ThinkPad E14 | [链接](https://github.com/5T33Z0/Lenovo-ThinkPad-E14-Gen-5-AMD-OpenCore) |  | OpenCore |
| thinkpad-t420s | [链接](https://github.com/tylerbnobleday-cmyk/thinkpad-t420s-opencore-efi) |  | OpenCore |
| ThinkCentre M900z | [链接](https://github.com/Radion-MacOS/LENOVO-M900Z-EFI-FOR-CATALINA) |  | OpenCore |
| Lenovo T470S | [链接](https://github.com/Seeker-65/Thinkpad-T470S-OpenCore) |  | OpenCore |
| thinkpad-p43s | [链接](https://github.com/bloomdevelop/thinkpad-p43s-macos) |  | OpenCore |
| lenovo-thinkpad-c13-yoga-chromebook | [链接](https://github.com/bons027/efi-lenovo-thinkpad-c13-yoga-chromebook-hackintosh) |  | OpenCore |
| Lenovo-M73 | [链接](https://github.com/Yuuki2026/Lenovo-M73-Hackintosh-EFI) |  | i3-4170 |
| ThinkCentre M920 | [链接](https://github.com/Sanqing678/Lenovo-ThinkCentre-M920-Hackintosh) |  | OpenCore |
| Thinkpad L570 | [链接](https://github.com/mati4693/thinkpad_L570_hackintosh) |  | OpenCore |
| Thinkpad X1 | [链接](https://github.com/Eridani075/thinkpad-x1c6-hackintosh-efi) |  |  |
| Thinkpad-t460s Sonoma | [链接](https://github.com/Asadexto/Thinkpad-t460s-hackintosh-Sonoma-EFI) |  |  |
| Lenovo ThinkPad X280 | [链接](https://github.com/Sanqing678/Lenovo-ThinkPad-X280-Hackintosh) [链接](https://github.com/91nedlawnavi/ThinkPad-X280-Hackintosh) |  | OpenCore |
| Lenovo-ThinkBook14IML | [链接](https://github.com/Karthik-kannekanti/Lenovo-ThinkBook14IML-EFI) |  | OpenCore |
| ThinkCentre M710q | [链接](https://github.com/Sanqing678/Lenovo-ThinkCentre-M710q-Hackintosh) |  | OpenCore |
| ThinkPad-P53 Sequoia | [链接](https://github.com/cucu-labs/ThinkPad-P53-Hackintosh-Sequoia-EFI) |  | OpenCore |
| Lenovo-Xiaoxin-Pro-13-2019 | [链接](https://github.com/2909177248-crypto/Lenovo-Xiaoxin-Pro-13-2019-Hackintosh-EFI) |  | OpenCore |
| Thinkcentre M910X | [链接](https://github.com/xiaoran007/Thinkcentre-M910X-Hackintosh-OC-EFI) |  | OpenCore |
| my T470s | [链接](https://github.com/userminer2/Thinkpad-T470s-Tahoe-OpenCore-EFI) |  | OpenCore |
| ThinkPad_L14_gen2a-5850u | [链接](https://github.com/hzyj377/EFI-ThinkPad_L14_gen2a-5850u-hackintosh) |  |  |
| LENOVO-IDEAPAD-SLIM-3-15ABR8-ryzen-7-DONT-USE-THIS- | [链接](https://github.com/vivaloscarpinchos2001-jpg/EFI-HACKINTOSH-LENOVO-IDEAPAD-SLIM-3-15ABR8-ryzen-7-DONT-USE-THIS-) |  |  |
| Lenovo IdeaPad Slim 3 15APR10 | [链接](https://github.com/ivan-32682/Lenovo_Ideapad_Slim_3_15APR10_Ryzen_7_7735HS_Hackintosh) | | Ryzen 7 7735HS / Radeon 680M / Sequoia 15.8 / MacBookPro16,3 |
| Lenovo-Xiaoxin-14IWL | [链接](https://github.com/QQXB-C/Lenovo-Xiaoxin-14IWL-Hackintosh) |  | OpenCore |
| 联想 flex3-1470/i5 5200u-hd5500    | [链接](https://github.com/xl120022/FLEX-3-1470-Mac-10.15.3-efi) |                                                              |                                                              |
| Thinkpad E14 Gen 1 | [链接](https://github.com/AniKulkarn/Hackintosh-ThinkPad-E14) | | |
| ThinkPad E14 Gen2 AMD | [链接](https://github.com/mgjuc/ThinkPad-E14-Gen2-Hackintosh) | | |
| ThinkPad E14 Gen2 Intel (i3-1115G4) | [链接](https://github.com/Shalinijha1/thinkpad-e14-gen2-hackintosh) | | i3-1115G4 / UHD 48EU / Sequoia 15.8 双系统（内置 EFI 启动） |
| ThinkPad E40                       | [链接](https://github.com/mendax1234/ThinkPadE40-Clover-EFI) | [链接](http://bbs.pcbeta.com/viewthread-1851317-1-1.html)    | ThinkPad E40                                                 |
| Lenovo 昭阳 E49                    | [链接](https://github.com/pangdahaiNo1/lenovo-E49-macos-efi) |                                                              |                                                              |
| ThinkPad E440                      | [链接](https://github.com/ZzMark/Thinkpad-E440-Hackintosh)   |                                                              |                                                              |
| ThinkPad E450C                     | [链接](https://github.com/zhangxuan1340/Hackintosh_E450C)    |                                                              |                                                              |
| ThinkPad E470                      | [链接(CLOVER)](https://github.com/y010204025/E470-clover) [链接(OC)](https://github.com/ihwf/Lenovo_ThinkPad_E470_Hackintosh)            |                                                              |                                                              |
| ThinkPad E480                      | [链接](https://github.com/aliyoge/Hackintosh-ThinkPad-E480) [链接](https://github.com/SukkaW/ThinkPad-E480-Hackintosh) [链接](https://github.com/Simplyph0/ThinkPad-E480-Hackintosh) | [链接](https://github.com/aliyoge/Hackintosh-ThinkPad-E480/blob/master/README.md) |                                                              |
| ThinkPad E490                      | [链接](https://github.com/dievdmitry/Thinkpad-E490-hackintosh) |                                                              |                                                              |
| ThinkPad E490s | [链接](https://github.com/KrauseKurt/e490s-opencore-hackintosh) | | |
| Thinkpad E495 | [链接](https://github.com/EraserCN/ThinkPad-E495-Hackintosh) | | |
| Thinkpad E595 | [链接](https://github.com/EraserCN/ThinkPad-E595-Hackintosh) | | |
| ThinkPad E540                      | [链接](https://github.com/wwbhl/E540)                        |                                                              |                                                              |
| ThinkPad E550                      | [链接](https://github.com/the-braveknight/Lenovo-ThinkPad-E550-DSDT-Patch) | [链接](https://www.tonymacx86.com/threads/guide-lenovo-thinkpad-e550-haswell-using-clover-uefi-10-11.214675/) | E550 四代 CPU                                                |
| ThinkPad E560                      | [链接](https://github.com/rsdev69/Lenovo-E560-Clover)        | [链接](https://www.tonymacx86.com/threads/stable-lenovo-e560-full-work.248842/) |                                                              |
| ThinkPad E570                      | [链接](https://github.com/SysConKonn/E570-Hackintosh)        | [链接](https://www.tonymacx86.com/threads/stable-lenovo-e560-full-work.248842/) |                                                              |
| Lenovo ThinkPad L14 Gen1 | [链接](https://github.com/soft98-top/Lenovo-ThinkPad-L14-Gen1-i7-10510u-Hackintosh) |  | |
| ThinkPad L430                      | [链接](https://github.com/yaza-putu/lenovo-thinkpad-l430)  [链接](https://github.com/FanFan177/efi-lenovo-l430--monterey)   |                                                              |                                                              |
| ThinkPad L440                      |                                                              |                                                              |                                                              |
| ThinkPad L470                      | [链接](https://github.com/SquarePeace/ThinkPadL470-OpenCoreEFI) [链接](https://github.com/SquarePeace/ThinkPadL470-OpenCoreEFI/blob/master/README.md) | |
| ThinkPad L480 | [链接](https://github.com/numancli/thinkpad-l480-hackintosh) | | i5-8250U / UHD 620 / OC 1.0.8 | |
| ThinkPad L490                      | [链接](https://github.com/twislyn/Hackintosh-ThinkPad-L490) [链接](https://github.com/Budhycc/Thinkpad-L490-intel-core-i5-8265u-hackintosh) | [链接](https://github.com/twislyn/Hackintosh-ThinkPad-L490/blob/master/README.md) |                                                              |
| Lenovo miix 520                    | [链接](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) |                                                              |                                                              |
| Lenovo Rescuer R720-15IKBN         | [链接](https://github.com/happylzyy/Hackintosh-Lenovo-R720)  |                                                              |                                                              |
| Lenovo Thinkpad P1 Gen1 | [链接](https://github.com/p455555555/Thinkpad-P1-EFI) | | |
| ThinkPad P51                       | [链接](https://github.com/MirkoCovizzi/thinkpad-p51-hackintosh) | [链接](https://github.com/MirkoCovizzi/thinkpad-p51-hackintosh/blob/master/README.md) | Thinkpad P51                                                 |
| ThinkPad P52 | [链接](https://github.com/liuyishengalan/ThinkPad-P52-Hackintosh-10.14.X-) [链接](https://github.com/liuyishengalan/ThinkPad-P52-P53-P72-P73-Hackintosh-10.15.x) | | 链接2=P52-P53-P72-P73<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| ThinkPad P15V Gen1                | [链接](https://github.com/ivan19871002/Thinkpad-P15V-Gen1-Hackintosh) |                                                              |                                                              |
| 拯救者 R720                        | [链接](https://github.com/Licoded/R720-15IKBN-EFI) [链接](https://github.com/chiasong/Lenovo-R720-Y520-Hackintosh-EFI)           |                                                              |                                                              |
| 锐 7000                            | [链接](https://github.com/839891627/Lenovo_RUI7000_Hackintosh) |                                                              | 联想 80WB 笔记本电脑                                         |
| ThinkPad S1 2017                   | [链接](https://github.com/bugprogrammer/hackintosh/tree/ThinkPad-S1-2017) |                                                              | ThinkPad S1 2017                                             |
| ThinkPad S1 2018                   | [链接](https://github.com/bugprogrammer/hackintosh/tree/ThinkPad-S1-2018) |                                                              | ThinkPad S1 2018                                             |
| Thinkpad T14 | [链接](https://github.com/nguyenminhhao9988/EFI-thinkpad-T14-gen-2-AMD) | | AMD Ryzen 7 5850U |
| ThinkPad T420 系列                 | [链接](https://github.com/tluck/Lenovo-T420-Clover)          | [链接](https://www.insanelymac.com/forum/topic/285678-lenovo-thinkpad-t420-with-uefi-only/?page=20&tab=comments#comment-1952283) | 包含 T420、T420s、T520、X220X220，<br />可通过修改支持到 10.14.x |
| ThinkPad T430                      | [链接](https://github.com/hai666l/T430-EFI)                  |                                                              |                                                              |
| ThinkPad T430s                     | [链接](https://github.com/hunga1ok/hackintosh-t430si7vga-clover-config) [链接](https://github.com/Xiaoheixu/Thinkpad-T430-s-OpenCorteBootloader) |                                                              |                                                              |
| ThinkPad T440s                     |                                                              |                                                              |                                                              |
| ThinkPad T440p                     | [链接](https://github.com/evy0311/t440p) [链接](https://github.com/jloisel/t440p)<br /> [链接](https://github.com/notthebee/t440p-hackintosh) [链接](https://github.com/VinylNerd/ThinkPad-T440P-OpenCore) | [链接](https://github.com/evy0311/t440p/blob/master/README.md) |                                                              |
| ThinkPad T450                      | [链接](https://github.com/jsassu20/ThinkPad-T450-Mojave)     |                                                              |                                                              |
| ThinkPad T450s                     | [链接](https://github.com/EchoEsprit/Hackintosh-Catalina-OpenCore-Lenovo-T450s-efi) [链接](https://github.com/jianzhao0806/ThinkPad-T450S-Hackintosh)<br />[链接](https://github.com/racka98/Lenovo-Thinkpad-T450-T450s-Hackintosh-Guide-Opencore) [链接](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad T460 系列                 | [链接](https://github.com/tluck/Lenovo-T460-Clover)          | [链接](http://www.insanelymac.com/forum/topic/315451-guide-lenovo-t460-macos-with-clover/) | 可支持 T460、T560、T470<br /> 和 T470p4 款机型               |
| ThinkPad T460p                     | [链接](https://github.com/totemofwolf/Thinkpad-T460p-OSX-EFI) |                                                              |                                                              |
| ThinkPad T460s                     | [链接](https://github.com/simprecicchiani/Thinkpad-T460s-macOS-OpenCore) |                                                              |                                                              |
| Thinkpad T470                      | [链接](https://github.com/evlon/t470p-oc) [链接](https://github.com/t0mmas0/T470-7300u-Hackintosh) |                                                              | I7-7500u                                                     |
| Thinkpad T470S                     | [链接](https://github.com/Altairko/Lenovo-T470s-Clover) [链接](https://github.com/YBN-JUAN/T470s-OpenCore-EFI) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) `00JT494`联想版 |
| ThinkPad T470p                     | [链接](https://github.com/lohcve/EFI_T470P)                  | [链接](https://github.com/lohcve/EFI_T470P/blob/master/README.md) | ThinkPad T470p                                               |
| ThinkPad T480                      | [链接](https://github.com/rhkjyn/T480-Hackintosh-FULL) [链接](https://github.com/stefanospin7/thinkpad-t480-hackintosh-tahoe) [链接](https://github.com/EETagent/T480-OpenCore-Hackintosh) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T480s                     | [链接](https://github.com/kk1987/T480s-hackintosh) [链接](https://github.com/bdragonh/T480S-BIGSUR-EFI)<br />[链接](https://github.com/bdragonh/T480S-BIGSUR-EFI) [链接](https://github.com/afh21-21/Thinkpad-T480s-Hackintosh-With-Touch) | [链接](https://github.com/kk1987/T480s-hackintosh/blob/master/README.md) | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T480s                     | [链接](https://github.com/kk1987/T480s-hackintosh) <br /> | [链接](https://github.com/kk1987/T480s-hackintosh/blob/master/README.md) | ThinkPad T480s<br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T490                      | [链接](https://github.com/yusifsalam/t490-macos) [链接](https://github.com/5T33Z0/Thinkpad-T490-Hackintosh-OpenCore) [链接](https://github.com/SanketRohilla/ThinkPad-T490-Hackintosh) |                                                              | Sonoma ~ Tahoe |
| ThinkPad X13 | [链接](https://github.com/lieInYourCloset/Thinkpad-X13-Hackintosh) | | i5-10210U / OpenCore |
| ThinkPad T14 G2 (Intel) | [链接](https://github.com/itzfurizugg/T14G2-Intel-EFI) [链接](https://github.com/BrunoBBS/thinkpad-T14-Gen2-hackintosh) [链接](https://github.com/alvanmarsel-prog/ThinkPad-T14-Gen2-Hackintosh-HDMI-Audio) | | OpenCore / OpCore-Simplify；WhateverXe 0.9.0 HDMI 音频 + Hotplug（Sequoia 15.8.5） |
| ThinkPad T14 Gen 1 | [链接](https://github.com/yuxunyang/ThinkPad-T14-Gen1-Hackintosh) [链接](https://github.com/MultimediaLucario/Lenovo-ThinkPad-T14-Gen-1-Intel) [链接](https://github.com/Baio1977/Lenovo-Thinkpad-T14) | | i7-10510U / UHD 620 / Sequoia 15.8.3 / OC 1.0.8 |
| ThinkPad T14 Gen 4 (Intel 13th) | [链接](https://github.com/chxnathanaels/T14g4-hackintosh) | | i7-1355U / Iris Xe / Tahoe 26.7.1 |
| Lenovo 83DG (i7-14700HX) | [链接](https://github.com/a67676767/lenovo-83dg-sequoia) | | i7-14700HX / RTX 4060 Laptop / Sequoia 15 / OC（ELAN06FA 触控板 + 13 USB 端口） |
| ThinkPad A485 | [链接](https://github.com/Rembosss/A485-Hackintosh) | | Ryzen 3 PRO 2300U / Vega 6 / RTL8822BE / Tahoe 26.7.3 / OC 1.0.8（EFI v18c） |
| Lenovo ThinkBook 14+ 2023 AMD | [链接](https://github.com/CarlShen114514/Thinkbook-14p-2023-hackintosh) | | Ryzen 7 7735H / Radeon 680M / AX210 / ALC257 / Tahoe 26.7.2 / OC 1.0.9（版本锁定 25G332） |
| ThinkPad X380 Yoga | [链接](https://github.com/kotakbiasa/ThinkPad-X380-Yoga-Hackintosh) | | OpenCore |
| ThinkPad E16 Gen 3 | [链接](https://github.com/keenerdavid18/thinkpad-e16-gen3-hackintosh) | | Core 7 240H / Iris Xe (NootedGreen) / Tahoe |
| 畅网 CW56-58 | [链接](https://github.com/wyfhbb/CW56-58-5825U-Hackintosh) | | Ryzen 7 5825U / RyzenHV / Sequoia |
| ThinkPad X1 Carbon 6th Gen（OC 1.0.2） | [链接](https://github.com/SanketRohilla/ThinkPad-X1C6-Hackintosh) | | 20KG / 安装后套件 |
| Thinkpad T495 | [链接](https://github.com/EraserCN/ThinkPad-T495-Hackintosh) | | |
| ThinkPad T530                      | [链接](https://github.com/m1qnet/ThinkPad-T530-Hackintosh) [链接](https://github.com/5T33Z0/Lenovo-T530-Hackinosh-OpenCore) [链接](https://github.com/sum1n-human/Lenovo-T530-Hackintosh-EFI) [链接](https://github.com/5T33Z0/Lenovo-T530-Hackintosh-OpenCore) |                                                              | i5-3380M / HD 4000 OCLP 根补丁 / Sequoia 15.8.3 + Tahoe 26.7.3 / OC 1.0.7 |
| ThinkPad T570                      | [链接](https://github.com/zxr615/ThinkPadT570_EFI)           |                                                              |                                                              |
| ThinkPad T580                      | [链接](https://github.com/CrazyPegAsus/ThinkPad-T580-Hackintosh) [链接](https://github.com/athlonreg/ThinkPad-T580-i7-8550u) |                                                              | 鸣谢：[CrazyPegasus](https://github.com/CrazyPegasus) / i7-8550U 版 OC 1.0.8（目标 Tahoe 26.7.3 未实机验证） |
| Lenovo U330/U430/U530 系列         | [链接](https://github.com/RehabMan/Lenovo-U430-Touch-DSDT-Patch) | [链接](https://www.tonymacx86.com/threads/guide-lenovo-ideapad-u330-u430-u530-using-clover-uefi.261722/) |                                                              |
| Lenovo V1000                       | [链接](https://github.com/LiuJiangshan/Lenovo-V1000-FHD)     |                                                              | 联想小新笔记本 V1000 FHD                                     |
| Lenovo V110-15ISK                  | [链接](https://github.com/ciccio-90/Lenovo_V110-15ISK_Hackintosh_OpenCore_macOS) |                                                              | i3-6006U                                                     |
| Lenovo V3000                       | [链接](https://github.com/Xc2333/Hackintosh-Lenovo-v3000-ISE) | [链接](https://github.com/Xc2333/Hackintosh-Lenovo-v3000-ISE/blob/master/README.md) | Lenovo V3000                                                 |
| Lenovo V310 15iKB                  | [链接](https://github.com/jacobmesier/V310-Hackintosh) [链接](https://github.com/ShirasuAzusa2233/Lenovo-V310-14IKB-Hackintosh)       |                                                              |                                                              |
| Lenovo V330 15IKB                  | [链接](https://github.com/Leebais/v330-15ikb-clover)         | [链接](https://www.tonymacx86.com/threads/guide-lenovo-v330-15ikb-using-clover-uefi-hotpatch.265841/) |                                                              |
| Lenovo V730-15IKB                  | [链接](https://github.com/VictorScilifen/LenovoV730-15IKB-Hackintosh) |                                                              |                                                              |
| Lenovo ThinkPad W530               | [链接](https://github.com/nghiant96/EFI-Thinkpad-W530-Hackintosh) |                                                              |                                                              |
| Lenovo-WEI6(威 6)                  | [链接](https://github.com/Tamshen/Lenovo-WEI6-Pro-13-IWL-Hackintosh) |                                                              | **Lenovo Thinkbook 13S**                                     |
| Lenovo xiaoxin air13 6th           |                                                              |                                                              | Intel 酷睿 i5 6200U                                          |
| Lenovo XiaoXin Air 13 IWL          | [链接](https://github.com/daliansky/Lenovo-Air13-IWL) [链接](https://github.com/darpaxyz/Lenovo-Air13-IWL-Hackintosh) <br /> | [链接](https://blog.daliansky.net/Lenovo-Xiaoxin-Air-13-macOS-Mojave-installation-tutorial.html) | 联想小新 Air 13 2018 IWL<br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Air 13 2021 (Intel) | [链接](https://github.com/mofapifeng1202/xiaoxin-2021-air-intel-hackintosh) | | 2021 款 Intel 版 |
| Lenovo XiaoXin Air15 IKBR          | [链接](https://github.com/czy1024/XiaoXin-Air15-IKBR-2018-EFI) [链接](https://github.com/wtsjw/XiaoXin-Air15-IKBR-2018-EFI) |                                                              |                                                              |
| Lenovo XiaoXin14 IWL 2019          | [链接](https://github.com/superbboy/Lenovo-XIAOXIN-14-2019-IWL-Hackintosh) |                                                              | 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Air 14 2019 IML     | [链接](https://github.com/lietxia/XiaoXinAir14IML_2019_hackintosh) |                                                              | 小新 Air14-2019 IML 10 代 i5-10210u                          |
| Lenovo XiaoXin Pro 13 2019/2020    | [链接](https://github.com/daliansky/XiaoXinPro-13-2019-hackintosh) [链接](https://github.com/zhouxiangfeng/XiaoXinPro13-Hackintosh-Sequoia-OC) [链接](https://github.com/evan-zhou-888/XiaoXinPro13-Hackintosh-Sequoia-OC) [链接](https://github.com/guoymai/xiaoxin-pro13-2019-tahoe-hackintosh) [链接](https://github.com/daliansky/XiaoXinPro-13-hackintosh) |                                                              | 联想小新 Pro 2019，网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Chao 5000           | [链接](https://github.com/Xc2333/Hackintosh-Lenovo-chao5000) [链接](https://github.com/masonsxu/Hackintosh-Lenovo-Chao5000) |                                                              | 联想潮 5000                                                  |
| Lenovo XiaoXin Rui 7000            | [链接](https://github.com/Erf172/Lenovo_XiaoXin_Rui7000_Hackintosh) | [链接](https://github.com/Erf172/Lenovo_XiaoXin_Rui7000_Hackintosh/blob/10.12/README.md) |                                                              |
| Lenovo XiaoXin Chao 7000           | [链接](https://github.com/periky/lenovo-xiaoxinchao7000-14ikbr-efi) |                                                              | 联想小新潮 7000，已支持 14 寸、<br />12.5 寸、13.3 寸，15 寸以及 <br />13.3 寸的完美支持后续会添加，<br />请期待…… |
| Lenovo XiaoXin V4000               | [链接](https://github.com/IBeliveDream/i7-5500u-macos)       |                                                              |                                                              |
| Lenovo Xiaoxin-15ARE 2020 | [链接](https://github.com/Zrc00/Lenovo-Xiaoxin-15ARE-AMD-4800U-Hackintosh) | | AMD 4800U |
| ThinkBook 13s G3 | [链接](https://github.com/HornHon/ThinkBook-13s-G3-ACN-OpenCore) | | AMD 5600U |
| ThinkPad X1 3rd                    | [链接](https://github.com/shockingpants/ThinkpadX1Y3) [链接](https://github.com/daipham31/ThinkPadX1-Gen3-EFI-Catalina)<br />[链接](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) | [链接](https://www.tonymacx86.com/threads/guide-thinkpad-x1-yoga-3rd-gen-20ld-with-mojave.261823/) | ThinkPad X1 3 代                                             |
| ThinkPad X1 Carbon 2015            | [链接](https://github.com/transtone/hackintosh/tree/master/x1c-2015) [链接](https://github.com/Derekxxzzyy/Thinkpad-X1-Carbon-3rd-Hackintosh-OC-EFI) <br />[链接](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad X1 Carbon 2016            | [链接](https://github.com/lzjqsdd/Thinkpad-X1C4-Hackintosh)  |                                                              | ThinkPad X1 Carbon 4th Gen                                   |
| ThinkPad X1 Carbon 5th gen         | [链接](https://github.com/B0hrer/Thinkpad-x1c-5th-gen-Hackintosh) |                                                              | (5th gen, released 2017)                                     |
| ThinkPad X1 Carbon 6th Gen         | [链接](https://github.com/tylernguyen/x1c6-hackintosh) [链接](https://github.com/RyoIkarashi/hackintosh-x1c6-with-native-wifi-card)<br />[链接](https://github.com/kushwavez/lenovo-x1c6-clover-efi) [链接](https://github.com/rattawat007/ThinkPad-X1C6-Hackintosh-Public) [链接](https://github.com/Jarvisnguyen99/hackintosh-thinkpad-x1-carbon-gen-6) | [链接](https://github.com/tylernguyen/x1c6-hackintosh/blob/master/README.md) | Thinkpad X1 Carbon 6th Gen                                   |
| ThinkPad X1 Yoga / Carbon          | [链接](https://github.com/LukaJankovic/Thinkpad-X1-20FQ-Hackintosh) | [链接](https://github.com/LukaJankovic/Thinkpad-X1-20FQ-Hackintosh/blob/master/README.md) | Thinkpad X1 Yoga / Carbon                                    |
| ThinkPad X1 Yoga 2018              | [链接](https://github.com/Jamesxxx1997/thinkpad-x1-yoga-2018-hackintosh) |                                                              |                                                              |
| ThinkPad X1 Extreme                | [链接](https://github.com/Errrneist/Hackintosh-Thinkpad-X1-Extreme) [链接](https://github.com/zysuper/Thinkpad-X1-extreme-EFI) | [链接](https://www.tonymacx86.com/threads/macos-10-14-0-thinkpad-x1-extreme-igpu-issue.263916/) | 如果没猜错，这货就是 x1 隐士，<br />好几个人问过，这下省事了 |
| ThinkPad X1C 6th                   | [链接](https://github.com/tylernguyen/x1c6-hackintosh)       | [链接](https://github.com/tylernguyen/x1c6-hackintosh/blob/master/README.md) | ThinkPad X1c 6th                                             |
| Thinkpad X1 Carbon Gen 7           | [链接](https://github.com/aidanchandra/x1c7-hackintosh)      |                                                              |                                                              |
| Thinkpad X1 Carbon Gen 8           | [链接](https://github.com/gammons/laptop-hackintosh-efi) [链接](https://github.com/liqili/Hackintosh-Thinkpad-EFI-X1C8)     |                                                              | liqili：Ventura 13.7.8 / AX201 / OC 1.0.7 |
| ThinkPad X13                     | [链接](https://github.com/shuai132/ThinkPad-X13-EFI)                                                                                                                                                                                                                                                                                |                                                                                                                                                               | i5-10210u                                                                         |
| ThinkPad X220                      | [链接](https://github.com/b-ggs/x220-hackintosh)             | [链接](https://github.com/b-ggs/x220-hackintosh/blob/master/README.md) | 支持 10.14+                                                  |
| ThinkPad X220                      | [链接](https://github.com/laris/Hackintosh-ThinkPad-X220-MacOS) |                                                              | ThinkPad-X220                                                |
| ThinkPad X230                      | [链接](https://github.com/littlegtplr/Hackintosh-X230-macOS) [链接](https://github.com/mighildotcom/X230-Hackintosh) | [链接](https://github.com/littlegtplr/Hackintosh-X230-macOS/blob/master/README.md) | ThinkPad X230                                                |
| ThinkPad X230                      | [链接](https://github.com/banhbaoxamlan/X230-Hackintosh)     |                                                              | ThinkPad X230                                                |
| ThinkPad X230i                     | [链接](https://github.com/fivestrong/Hackintosh-X230i-macOS) |                                                              |                                                              |
| ThinkPad X250                      | [链接](https://github.com/Janolan/x250-hackintosh) [链接](https://github.com/qwerty12/X250-Hackintosh) [链接](https://github.com/teddytaod/mac-catalina-thinkpad-x250) [链接](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad X260 系列                 | [链接](https://github.com/daliansky/ThinkPad-X260-hackintosh) | [链接](https://github.com/daliansky/ThinkPad-X260-hackintosh/blob/master/README.md) | ThinkPad X260<br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Thinkpad x390-yoga                 | [链接](https://github.com/Liu-wenxiang/Thinkpad-X390-Yoga-Clover) |                                                              |                                                              |
| ThinkPad X390                      | [链接](https://github.com/mendax1234/ThinkpadX390-Opencore-EFI) | [链接](http://bbs.pcbeta.com/viewthread-1852139-1-1.html)    | ThinkPad X390(39CD)                                          |
| ThinkPad Z16 Gen 1 (21D4FVT001) | [链接](https://github.com/DocPang/ThinkPad-Z16-Gen1-Hackintosh-OpenCore) | | Ryzen 7 PRO 6850H / 6950H / 6650H / Radeon 680M + RX 6500M / 16" 4K OLED / OC 1.0.8 / Tahoe 26.7.3 |
| Lenovo Y50(70) 系列                | [链接](https://github.com/RehabMan/Lenovo-Y50-DSDT-Patch) <br />[链接](https://github.com/GeekyCoder7/OpenCore-EFI-Lenovo-Y50-70) | [链接](https://www.tonymacx86.com/threads/guide-lenovo-y50-uhd-or-1080p-using-clover-uefi.261723/) | Y50(70)1080P 和 4K 版本<br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Lenovo IdeaPad 530s                | [链接](https://github.com/corint1/Hackintosh-Lenovo-IdeaPad-530s-14ikb) |                                                              | 感谢：[39 军小兵张](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo Ideapad S340/S540           | [链接](https://github.com/IvanAleksandrov94/Lenovo-s340-s540-Big-Sur-OpenCore-i5-8265u) |                                                              |                                                              |
| Lenovo IdeaPad Y410P               | [链接](https://github.com/Z39/Y410p-OS-X-Clover-Hotpatch)    |                                                              | 感谢：[39 军小兵张](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo IdeaPad Y430P               | [链接](https://github.com/Z39/Y430p-OS-X-Clover-Hotpatch)    |                                                              | 感谢：[39 军小兵张](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo IdeaPad Y510P               | [链接](https://github.com/Z39/Y510p-OS-X-Clover-Hotpatch)    |                                                              | 感谢：[39 军小兵张](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo Y520/Y720                   | [链接](https://github.com/the-braveknight/Lenovo-Y520-macOS) [链接](https://github.com/adrianjagielak/lenovo_y520_efi) | [链接](https://www.tonymacx86.com/threads/guide-lenovo-legion-y520-y720-using-clover-uefi.261009/) | 联想 Y520 及 Y720                                            |
| Lenovo Legion 5 17ACH6H | [链接](https://github.com/danielrumata/Legion-5800H-Hackintosh) |  | AMD Ryzen 5800H & NVIDIA RTX 3060 |
| Legion 5 15IMH05a                | [链接](https://github.com/abhishek110022/Legion-5-15IMH05a-Hackintosh)                                                                                                                                                                                                                                                              |                                                                                                                                                               |                                                                                   |
| Legion 5 15ARH05H | [链接](https://github.com/Aliezan/Legion-5-15ARH05H-EFI) | | **AMD RYZEN7 4800H** |
| Lenovo Legion 5i                   | [链接](https://github.com/LuckyCrack/Legion-5i-EFI) [链接](https://github.com/abhishek110022/Legion-5-15IMH05a-Hackintosh) |                                                              | i5-10300H                                                    |
| Lenovo Legion Y520                 | [链接](https://github.com/adrianjagielak/lenovo_y520_efi)    |                                                              |                                                              |
| Lenovo Legion Y530                 | [链接](https://github.com/adrianjagielak/lenovo_y530_efi)    |                                                              |                                                              |
| Lenovo Legion Y545                 | [链接](https://github.com/indowebdeveloper/LegionY545_BigSur) |                                                              |                                                              |
| Lenovo Y700-17ISK | [链接](https://github.com/thedaveesky/lenovo-y700-hackintosh) | | |
| Lenovo Legion Y7000                | [链接](https://github.com/hnie-xwz/EFI)                      | [链接](https://github.com/hnie-xwz/EFI/blob/macOs10.14/readme.md) | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Legion Y7000-1060           | [链接](https://github.com/TioaTyan/Lenovo_Legion_Y7000-1060_Hackintosh) | [链接](https://github.com/TioaTyan/Lenovo_Legion_Y7000-1060_Hackintosh/blob/master/README.md) | Lenovo_Legion_Y7000-1060                                     |
| Lenovo Legion Y7000<br />Y530 系列 | [链接](https://github.com/xiaoMGitHub/Lenovo_Y7000-Y530_Hackintosh/) [链接](https://github.com/ahossny/Legion-Y530-Hackintosh) |                                                              | 全新完美 EFI，舍弃了小键盘                                   |
| Lenovo Y7000P 81T1                 | [链接](https://github.com/gclm/Hackintosh-LEGION-Y7000P-I7-9750H) |                                                              | I7-9750H                                                     |
| Lenovo Y9000X                      | [链接](https://github.com/programbw/y9000x) [链接](https://github.com/hsd815/Y9000X-4K-hackintosh) [链接](https://github.com/WangRicky/Y9000X-HACKINTOSH) [链接](https://github.com/snxiang/Y9000X-Hackintosh-FHD-OpenCore) |                                                              | 支持 CNVi 直插 m.2 网卡，网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo R9000P | [链接](https://github.com/EricMoin/R9000P2021-AMD5800H-Hackintosh) | | AMD 5800H |
| Lenovo Y9000X 2020                 | [链接](https://github.com/Corazon0513/Y9000X-2020-i9-Hackintosh) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| 拯救者 Y9000X 2022 (Y9000X IAH7) | [链接](https://github.com/tarnishedxx/hackintosh-y9000x22) | | i5-12500H / Iris Xe / RTX 3060 / 3840x2400 / Tahoe 26.7.3 |
| Lenovo Yoga 3 Pro 1370             | [链接](https://github.com/gdllzkusi/hackintosh--lenovo-Yoga-3-Pro-1370) | [链接](https://github.com/gdllzkusi/hackintosh--lenovo-Yoga-3-Pro-1370/blob/master/README.md) | 联想 yaga3/pro                                               |
| ThinkPad Yoga 12                   | [链接](https://github.com/gartempe/MacOS-Thinkpad-Yoga-12) [链接](https://github.com/kymodoke/MacOS-Thinkpad-Yoga-12) | [链接](https://github.com/gartempe/MacOS-Thinkpad-Yoga-12/blob/master/README.md) [链接](https://github.com/kymodoke/MacOS-Thinkpad-Yoga-12/blob/master/README.md) |                                                              |
| Thinkpad S1 Yoga 12                | [链接](https://github.com/Huarch/Thinkpad-S1-yoga12-Hackintosh) [链接](https://github.com/tidelust/OC-ThinkPad-Yoga-12) | [链接](https://github.com/Huarch/Thinkpad-S1-yoga12-Hackintosh) |                                                              |
| Lenovo Yoga3 14                    |                                                              |                                                              |                                                              |
| Lenovo Yoga3 11                    |                                                              |                                                              |                                                              |
| Lenovo Yoga 13IKB                  | [链接](https://github.com/dragonflylee/Yoga13-Hackintosh)    |                                                              |                                                              |
| Lenovo Yoga 370                    | [链接](https://github.com/ouxuebo/YOGA370-clover) [链接](https://github.com/geoleonsh/clover-EFI-yoga-370) |                                                              |                                                              |
| Lenovo Yoga X390 | [链接](https://github.com/Chitpixel/X390-OC-EFI) | | |
|  |  | | |
| Lenovo Yoga 520 14IKB              | [链接](https://github.com/gasperTheGhost/Yoga-520-Hackintosh) |                                                              |                                                              |
| Lenovo Yoga 710-14isk 80TY         | [链接](https://github.com/yutayouguan/EFI)                   |                                                              | i5-6200U                                                     |
| Lenovo Yoga 710                    | [链接](https://github.com/xiaoxx970/Hackintosh-Mojave-for-Lenovo-Yoga710) [链接](https://github.com/newham/yoga710-7500u-oc-bigsur)<br />[链接](https://github.com/newham/yoga710-7500u-oc-bigsur) |                                                              |                                                              |
| Lenovo Yoga 720                    | [链接](https://github.com/bugprogrammer/hackintosh/tree/Lenovo-yoga-720-13ikb-7200u) |                                                              | Lenovo Yoga 720-13IKB                                        |
| Lenovo Yoga 720                    |                                                              |                                                              | Lenovo Yoga 720-12IKB                                        |
| Lenovo Yoga 730                    | [链接](https://github.com/dragonflylee/Yoga-730-hackintosh)  |                                                              | Lenovo Yoga 730-13IKB                                        |
| Lenovo Yoga C740-14IML             | [链接](https://github.com/ThrRip/OpenCore-EFI-Laptop-Lenovo-YOGA-C740-14IML) [链接](https://github.com/Carlosjavierdlp/C740-14iml-BigSur) |                                                              |                                                              |
| Lenovo Yoga S740                   | [链接](https://github.com/frozenzero123/YOGA-S740)           |                                                              | i7 1065G7                                                    |
| Lenovo Yoga 910 13IKB              | [链接](https://github.com/wjz304/Hackintosh-EFI-Lenovo-Yoga-910-13IKB) |                                                              |                                                              |
| Lenovo Yoga Duet 2020 | [链接](https://github.com/eenie/YogaDuet-Hackintosh-EFI-OC) [链接](https://github.com/Aben8848/yoga-duet-2020-hackintosh) | | i5-10210U / UHD 620 / AX201 / Sequoia 15.8.5 触屏完整存档 |
| Lenovo Z50(40)/70 系列             | [链接](https://github.com/the-braveknight/Lenovo-X50-macOS)  | [链接](https://www.tonymacx86.com/threads/guide-lenovo-z50-70-z40-70-g50-70-g40-70-using-clover-uefi.261787/) | Lenovo Z50-70/Z40-70 Lenovo G50-70/G40-70                    |
| Lenovo Miix510                     | [链接](https://github.com/Aexus/hackintosh-ideapad-miix510) [链接](https://github.com/liuwaei/Lenovo-Miix510-EFI-Clover-for-MacOS-10.14.X) |                                                              | Lenovo-Miix510                                               |
| Lenovo Miix-520                    | [链接](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) | [链接](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) | Lenovo-Miix-520                                              |
| Lenovo Miix4                       |                                                              |                                                              | Lenovo-Miix4（700）                                          |
| Lenovo Miix720                     | [链接](https://github.com/jennie26/Lenovo-Miix-720-Hackintosh) |                                                              |                                                              |
| Thinkstation P910                  | [链接](https://github.com/crazyi/Hackintosh_Thinkstation_P910) |                                                              |                                                              |
| Lenovo Yoga 920 13IKB              | [链接](https://github.com/qxuchn/YOGA920-Hackintosh)         |                                                              |                                                              |
| Lenovo Yoga 9 15IMH5 | [链接](https://github.com/sunbos/Yoga-9-15IMH5-Hackintosh) | | I9-10980HK |
| Lenovo Z410                        | [链接](https://github.com/chencaidy/Hackintosh-OC-Lenovo-Z410) |                                                              |                                                              |
| ThinkPad T470 | [链接](https://github.com/ShimotsukiMerin/T470-Hackintosh) |  | OpenCore |
| ThinkPad T470s | [链接](https://github.com/Alexljz789/Thinkpad-T470s-Ventura-EFI) | | Ventura / OC / Sunrise Point |
| Lenovo Legion 5 Pro 2025 | [链接](https://github.com/KSLengYu/Legion5Pro-2025-Hackintosh) |  | Arrow Lake-HX + RTX 5070 + MT7925 / Tahoe 26.7.3（实验） |
| Lenovo Legion 5 Pro 2022 | [链接](https://github.com/ToadOnbekend/Lenovo-Legion-5-Pro-2022-6800H-Hackintosh-EFI) | | Ryzen 7 6800H / Radeon 680M / Sequoia 15 |
| Lenovo Yoga Slim 6 14IRH8 | [链接](https://github.com/palermostest25/lenovo-yoga-slim-6-14irh8-hackintosh) |  | i7-13700H / Iris Xe (WhateverXe) / OLED / Tahoe 26.7.2 |
| ThinkPad T14s Gen 6 | [链接](https://github.com/jiachao2020/t14s-hackintosh) | | 骁龙 X1E-78-100 / macOS 27 arm64e 原生适配（基于 sqlsec/Snapdragon-Hackintosh） |
| ThinkPad T14 Gen3 | [链接](https://github.com/kiki59665/ThinkPad-T14-Gen3-Hackintosh-EFI) | | i5-1250P / Iris Xe WhateverXe / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,2 |
| Lenovo IdeaPad Slim 5 14AKP10 | [链接](https://github.com/farhnkrnapratma/hackintosh-ideapad-slim5-ryzen-ai) | | Ryzen AI 5 330 (Zen 5) / Tahoe 26 安装笔记与脚本 |
| Lenovo Legion R9000P 2025 (ADR10) | [链接](https://github.com/keqiangxiao520/Legion-R9000P-ADR10-Tahoe-OC) | | Ryzen 9 8945HX / RTX 5060 / RTL8922AE / Tahoe 无线修复记录 |
| Lenovo G50-70 (type 20351) | [链接](https://github.com/artsbyankit/g50-70-monterey-hackintosh) | | i3-4030U Haswell / HD 4400 / 12GB DDR3 / CX20751/2 alcid=3 / RTL8723BE（无 Wi-Fi）/ 电池失效、睡眠未测 / OC 1.0.8 / Monterey 12.7.6 / MacBookPro11,4 |
| ThinkPad T14p Gen 1 2023 (21J70009CD) | [链接](https://github.com/marshaltang/t14p-2023-irisXe-Hackintosh) | | i5-13500H / Iris Xe 0xA7A0 2240×1400 / WhateverXe 0.9.0 + Graphics 0.4.6 / AX211 ForbiddenItlwm 0.7.0 / Conexant SN6140 layout-id=15 / Tahoe 26.7.1 / OC 1.0.8 |
| Lenovo 启天 A7400 AIO | [链接](https://github.com/fushuqian/Hackintosh-for-Lenovo-A7400-AIO-PC) | | 主板 15133-1 H110 / i3-6100 / HD 530 / ALC235 / BCM4360 / Monterey 12.7.6 / OC 1.0.8 / iMac17,1 |
| ThinkBook 16 G5+ APO (21J2) | [链接](https://github.com/asdf12303116/Lenove-ThinkBook-G5-APO-Hackintosh) | | R7 7840H / 780M 1002:15BF / Tahoe 26.6.2 / OC 1.0.8 / MacBookPro16,1 / 仅 RTL8168 有线 / 未启用声卡、Wi-Fi/蓝牙、电池、睡眠 |
| 小新 Pro 14 2021 (82GH) | [链接](https://github.com/fujione/xiaoxin-pro14-2021-hackintosh) | | i5-1135G7 / Iris Xe 8086:9A49 / AX201 / SK Hynix BC711 512GB / Tahoe 26.7.4 / OC 1.0.8 / MacBookPro16,2 / 必须替换 SMBIOS |
| Lenovo IdeaPad 320 | [链接](https://github.com/Long0823-1/IdeaPad-320-Hackintosh) | | i5-8250U / UHD 620 / ALC230 / ELAN0611 / macOS 26 Tahoe / MacBookPro15,2 |
| Lenovo Yoga Slim 7-13ACN05 (82CY) | [链接](https://github.com/nostalfinals/Lenovo-82CY-Hackintosh) | | macOS Sequoia（进行中，AI 辅助） |
| Lenovo Y7000 2019 (i5-9300F) | [链接](https://github.com/bppec/Lenovo-Y7000-2019-Hackintosh) | | i5-9300F 无核显 / GTX 1650 / AC 9560 / NullMoth 3.3 / Tahoe 26.7.5（个人实机归档） |
| Lenovo ThinkBook 16p G6 IAX (2025 Intel) | [链接](https://github.com/okk788/ThinkBook-16p-1401-Hackintosh) | | Core Ultra 7 255HX / RTX 5060 / 1401 3.4.1 / Tahoe 26.7.5 / OC 1.0.9 派生 |
| Lenovo 小新 14 IAH8 (83BF) | [链接](https://github.com/3324572/Lenovo-Xiaoxin14-IAH8-Hackintosh) | | i5-12450H / UHD 46A3 / WhateverXe 线性保护补丁 / OC 1.0.8 |

### LG

| 机型名称               | 发布地址                                                     | 教程地址 | 备注     |
| ---------------------- | ------------------------------------------------------------ | -------- | -------- |
| 14Z980-GA50K | [链接](https://github.com/sesnowra/14Z980-GA50K_Hackintosh_EFI) |  | I5-8250U |
| LG Gram 13z980         | [链接](https://github.com/suzuke/LG-Gram-13z980-Opencore)    |          | OC       |
| LG 14U53               | [链接](https://github.com/vivzero/LG14u53-hackintosh)        |          |          |
| LG Gram 14Z90N         | [链接](https://github.com/vivzero/LG-14Z90N-hackintosh)      |          |          |
| LG Gram 14Z970 | [链接](https://github.com/eungyeol15/LG_Gram_14Z970_Hackintosh) | | OpenCore |
| LG Gram 14z980         | [链接](https://github.com/ShiningXu/LG-Gram-macOS)           |          |          |
| LG Gram14 Z990         | [链接](https://github.com/myd986/LG-gram-14z990)             |          |          |
| LG Gram 15Z980-G.AA52C | [链接](https://github.com/ice-black-tea/LG-15Z980)           |          |          |
| LG Gram17 Z90n         | [链接](https://github.com/whca/lg-gram-17z90n-EFI) [链接](https://github.com/AskDavis/LG-Gram-17Z90N) |          | OC 0.6.9 |
| LG Gram Z980           | [链接](https://github.com/ShiningXu/LG-Gram-macOS)           |          |          |
| LG gram Style 16 (16Z90RS) | [链接](https://github.com/coolchenK/LG-gram-16Z90RS-Hackintosh) |          | i5-1340P / Iris Xe / OC 1.0.8 / Sequoia 15.8.2 |
| MSI B650M | [链接](https://github.com/Sanqing678/MSI-B650M-GAMING-PLUS-WIFI-Hackintosh) |  | OpenCore | Ryzen 7 7800X |

### Mechrevo 机械革命

| 机型名称                 | 发布地址                                                                                               | 教程地址                                                           | 备注                                |
| ------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ | ----------------------------------- |
| Mechrevo Z2              | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo Z2 Air          | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X8ti            | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X8ti Plus       | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo S1              | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh) [链接](https://github.com/lgs3137/MR_S1-macOS) [链接](https://github.com/xiaoliutalk/Mechrevo_S1_Hackintosh) | [链接](https://github.com/lgs3137/MR_S1-macOS/tree/master/Install) | I5-8250U/I7-8550u Mx150             |
| Mechrevo S1              | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I5-8265U/I7-8565u Mx250             |
| Mechrevo X2              | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo S1 PLUS         | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X7TI            | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I7-6700HQ/I7 7700HQ                 |
| Mechrevo X7TI-S          | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I7-7700HQ GTX1070/GTX1060           |
| Mechrevo X6TI            | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X6TIS           | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    |                                     |
| Mechrevo X1              | [链接](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-7700HQ/GTX1060                   |
| Mechrevo Z2 / X8Ti 系列  | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [链接](https://www.bilibili.com/video/av81263778)                  | 准系统型号：同方 GK5CN6Z/GK5CN5Z    |
| Mechrevo Z2 Air          | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [链接](https://www.bilibili.com/video/av81263778)                  | 准系统型号：同方 GK5CN6X/GK5CN5X    |
| Mechrevo Z2-G / Z2 Air-G | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [链接](https://www.bilibili.com/video/av81263778)                  | 准系统型号：同方 GK5CP6X/GK5CP5X    |
| Mechrevo X3              | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [链接](https://www.bilibili.com/video/av81263778)                  | 准系统型号：同方 GK7CP6R            |
| 机械革命 Umi Pro 2       | [链接](https://github.com/Xhichn/Hackbook_MECHREVO_Umi_Pro_II)                                         |                                                                    |                                     |
| 机械革命 Code01 Ver 2.0 | [链接](https://github.com/gxvince/Hackintosh-Code01) | | Ryzen 7 6800H / Radeon 680M 120Hz Metal 3 / Tahoe 26.7.2 |
| 机械革命 翼龙 15 Pro (8845H) | [链接](https://github.com/NekoMirra/phoenix-hackintosh-toolkit) [链接](https://github.com/marco0158/mechrevo-yilong15pro-hackintosh) | | Ryzen 7 8845H + RTX 4060/4070 Laptop / 780M 无驱动（NullMoth 解 H.264-HEVC 解码） / MT7922 / Tahoe 26.7.2–26.7.5 |
| 机械革命 极光 X16 | [链接](https://github.com/LouisMaoKun/MECHREVO-JiguangX16-Hackintosh) | | i7-12800HX + RTX 4070（无 Metal，HX 平台 UHD 770 不支持）/ Intel Wi-Fi / Sequoia 15 / MacBookPro16,2 |
| 机械革命 旷世 X | [链接](https://github.com/encoXJH/hackintosh-Mechanical-Revolution) | | i7-14650HX / RTX 5060（需 1401 驱动）/ AX201 / Tahoe 26.7.1 |
| 机械革命 耀世 16Ultra | [链接](https://github.com/hantong1/Mechrevo-255HX-RTX5060-Hackintosh-EFI) | | Core Ultra 7 255HX / RTX 5060（需 1401 驱动）/ Tahoe 26.7.3 / OC 1.0.9 / MacBookPro16,2 |
| 机械革命 蛟龙 15 Pro | [链接](https://github.com/QAQxiaoyu14/mechrevo-jiaolong15pro-hackintosh-journey) | | Ryzen 7 7435H / RTX 4060 / MT7922 / Sequoia 15.8.4 实机历程记录（开机稳定性实验） |
| 机械革命 蛟龙 16 Pro | [链接](https://github.com/Dream-Jiaozi/Jiaolong16Pro-Hackintosh) | | Ryzen 7 H255 + RTX 5050 / Sequoia 15.8.1 / OC 配置与硬件笔记（已脱敏） |
| 机械革命 无界 15X (8745HS) | [链接](https://github.com/Fffdmin/MECHREVO-WUJIE15X-8745HS-Hackintosh) | | 8745HS / Radeon 780M |
| 机械革命 恒悦 E14 | [链接](https://github.com/GeekZed/Mechrevo-E14-i7-13620H-Hackintosh) | | i7-13620H / Tahoe 26 |7922 / ALC256 / Sequoia 15.8.1 / MacPro7,1（配置参考包，非完整 EFI） |
| 机械革命 星耀14 255 | [链接](https://github.com/yuyufeimike-commits/MECHREVO-Xingyao14-255-780M-macOS-Tahoe-Hackintosh) | | Ryzen 7 H 255 / Radeon 780M / PhxNativeMetal v79 / 120Hz / Tahoe 26.7.3 / OC 1.0.8 |

### MSI 微星

| 机型名称                  | 发布地址                                                                                                                                                                                                  | 教程地址                                                                             | 备注            |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | --------------- |
| MAG B460M | [链接](https://github.com/Sanqing678/MSI-MAG-B460M-MORTAR-Hackintosh) [链接](https://github.com/leggod/B460M-MORTAR-Hackintosh) |  | OpenCore | i5-10400F | AMD Radeon RX 5500 |
| MSI GE60 2OC/2OD/2OE      | [链接](https://github.com/xusos/Hackintosh-EFI)                                                                                                                                                           |                                                                                      |                 |
| MSI GE60 2PL-403XCN       | [链接](https://github.com/ice-black-tea/MSI-GE60) [链接](https://github.com/cs950809/MSI-GE60-2PL-403XCN-Hackintosh)                                                                                      |                                                                                      |                 |
| MSI GE63 Raider RGB 8RE   | [链接](https://github.com/skyline75489/Hackintosh-MSI-GE63-Raider-RGB-8RE)                                                                                                                                |                                                                                      |                 |
| MSI GE70 2OE              | [链接](https://github.com/psety/MSI-GE70-2OE-Catalina-Hackintosh)                                                                                                                                         |                                                                                      |                 |
| MSI GE70 2PC              | [链接](https://github.com/alxzoomer/msi-ge70-2pc-hackintosh)                                                                                                                                              |                                                                                      |                 |
| MSI GE72 2QE              | [链接](https://github.com/ksmrp/msi-ge70-2qe-hackintosh)                                                                                                                                                  |                                                                                      |                 |
| MSI GE72VR Apache Pro-416 |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI GF63                  | [链接](https://github.com/oscarrock/hackintosh-msi-gf63-thin-9SC)                                                                                                                                         |                                                                                      |                 |
| MSI GF63 8RD | [链接](https://github.com/yasinerarslan/GF63.8RD.Hackintosh.OpenCore) | | |
| MSI GF63 9SCSR 846VN | [链接](https://github.com/estherowo/MSI-GF63-9SCSR-846VN-OpenCore) | | |
| MSI GF63-10               | [链接](https://github.com/rohanbojja/MSI-GF-63-10) [链接](https://github.com/RicardoSync/hackintosh-msi-gf63-opencore)                                                                                                                                                        |                                                                                      |                 |
| MSI GF63 thin 9sc         | [链接](https://github.com/LongBody/EFi-Hackintosh-MSi-GF63-thin-9sc)                                                                                                                                      |                                                                                      |                 |
| MSI GF63 Thin 9RCX        | [链接](https://github.com/Tetovsk1/MSI-GF63-9RCX-Tahoe-EFI) | | i5-1035G7 / UHD 630 / Wi-Fi / BT / AirDrop / Handoff / macOS Tahoe 26.7.3 / OC 1.0.8 |
| MSI GF63 Thin 9SCXR | [链接](https://github.com/rahulhingve/Hackintosh-MSI-GF63-Thin-9SCXR-Tahoe-NullMoth) [链接](https://github.com/rahulhingve/Hackintosh-Msi-GF63-Thin-9SCXR-Sonoma) | | i7-9750H / UHD 630 + GTX 1650 Max-Q（NullMoth 3.4.1 / Metal 4）/ SimpleHDA 1.0.3 / Tahoe 26.7.4 / MacBookPro16,1 |
| MSI GF75                  | [链接](https://github.com/PeenkLion/Laptop-Hackintosh-EFI)                                                                                                                                            |                                                                                                                                            |                 |
| MSI GL62M 7RD             | [链接](https://github.com/0ranko0P/GL62M-7RD-Hackintosh)                                                                                                                                                  |                                                                                      |                 |
| MSI GL62M 7RDX            | [链接](https://github.com/ForceGT/Hackintosh--MSIGL62M-7RDX) [链接](https://github.com/zqwad/MSI-GL62M-7RDX-OpenCore-EFI)                                                                                                                                              |                                                                                      | i5-7300HQ / HD 630 / Ventura |
| MSI GL62M 7REX            | [链接](https://github.com/rlindsberg/Hackintosh-On-MSI-GL62m-7REX)                                                                                                                                        |                                                                                      |                 |
| MSI GL 63-8RC             | [链接](https://github.com/devendramilmile121/msigl638rc-hackintosh-efi)                                                                                                                                   |                                                                                      |                 |
| MSI GL63-8RE              |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI GL65 Leopard 9SCXR | [链接](https://github.com/dushan12k/msi-gl65-leopard-9scxr-) | | |
| MSI GL72M-7RDX            | [链接](https://github.com/jbwharris/hackintosh-msi-GL72M-7RDX)                                                                                                                                            | [链接](https://github.com/jbwharris/hackintosh-msi-GL72M-7RDX/blob/master/README.md) |                 |
| MSI GP62 6QG-1071XCN      | [链接](https://github.com/chuxubank/MSI-GP62-Hackintosh)                                                                                                                                                  |                                                                                      | 微星 GP62       |
| MSI GP76 10th      | [链接](https://github.com/y010204025/MSI_GP76_10th_macOS)  |                                                                                      | 微星 GP76 10th,可能还适用于GT76、GE76、GE66、GS66等9代、10代机型，未测试，可以尝试在这基础上修改       |
| MSI GS63VR-7RF            | [链接](https://github.com/guitaoliu/MSI-GS63VR-Hackintosh)                                                                                                                                                |                                                                                      |                 |
| MSI GS65	|[链接](https://github.com/charlesSheep/-gs65-opencore-eif#msi-gs65-261n-opencore-eif)	|[GS75](https://github.com/ErrorErrorError/msi-gs65-gs75-hackintosh) [GS75](https://github.com/ErrorErrorError/msi-gs65-8se-opencore-macos)	|		|
| MSI GS65 Stealth Thin 8RF | [链接](https://github.com/vladichimescu/msi-gs65-hackintosh)                                                                                                                                              |                                                                                      |                 |
| MSI GS65 8SE              | [链接](https://github.com/ErrorErrorError/msi-gs65-8SE-hackintosh)                                                                                                                                        |                                                                                      |                 |
| MSI GS65 9SE | [链接](https://github.com/gkShine/MSI_GS65_9SE_EFI) | | |
| MSI GS66 Stealth | [链接](https://github.com/zhujinle/MSI-GS66-Stealth-OC-Hackintosh) | | |
| MSI GS73VR 7RF            | [链接](https://github.com/dogukanoksuz/msi-gs73vr-7rf-macOS)                                                                                                                                              |                                                                                      |                 |
| MSI GT60 16F4 | [链接](https://github.com/lakent/MSI-16F4-Hackintosh) | | |
| MSI GV62 7RE              | [链接](https://github.com/amogh-w/Hackintosh-MSI-GV62-7RE)                                                                                                                                                |                                                                                      |                 |
| MSI H510M | [链接](https://github.com/oasteroasteroaster-jpg/EFI-MSI-H510M-A-PRO-i5-10400F-RX580) |  | OpenCore | i5-10400F |
| MSI Modern 14 C13M (MS-14J1) | [链接](https://github.com/AadiVIP/msi-modern-14-c13m-tahoe) | | i5-1335U / Iris Xe 80EU / Tahoe 26.7.1 / OC 1.0.8（内建音频未驱动） |
| MSI Modern 14 C12MO | [链接](https://github.com/developerasaad/AlderLakeAudio) | | i5-12450H / ALC256 / Sequoia（定制 AppleALC + TGLDmic 麦克风驱动） |
| MSI Modern 15 A10M        | [链接](https://github.com/hla63/Msi-modern-15-Hackintosh) [链接](https://github.com/AndresGarciaSobrado91/MSI-Modern15-Hackintosh)                                                                        |                                                                                      |                 |
| MSI Modern 15 A5M         | [链接](https://github.com/saeidex/ryzentosh-msi-modern-15)                                                                                                                                                |                                                                                      | AMD Ryzen 5 5500u |
| MSI PL62 7RC              | [链接](https://github.com/juanlatorre/MSI-PL62-7RC-OC-Hackintosh)                                                                                                                                         |                                                                                      | Intel i5-7300HQ |
| MSI Prestige 15           | [链接](https://github.com/KerKerOgh/MSI-Prestige-15-Hackintosh) [链接](https://github.com/wgjas2/MSI-Prestige-15-Hackintosh)<br />[链接](https://github.com/naturalBlacksmith/hackintosh-msi-prestige-15) |                                                                                      |                 |
| MSI PS63 Modern 8RC       |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI-GV62_7RD | [链接](https://github.com/rahulsinghaspqwv/MSI-GV62_7RD-EFI-Hackintosh) |  | i7-7700HQ | Intel UHD Graphics |
| MSI-GS66 | [链接](https://github.com/SummerEmber/MSI-GS66) |  | OpenCore | i7-10750H | Intel UHD Graphics |
| MSI Z790 Gaming | [链接](https://github.com/Lortunate/msi-z790-i7-14700kf-hackintosh) |  | OpenCore | i7-14700kf | AMD Radeon RX 6750 |
| MSI B850M-G | [链接](https://github.com/icliberen/hackintosh-opencore-sequoia-tahoe-msi_b850m_g-ryzen5_9600x-rx570-rx5500xt) |  | OpenCore | ryzen5 | AMD Radeon rx5500 |


### Razer Blade 雷蛇

| 机型名称                           | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Razer Blade 15 Base Model          | [链接](https://github.com/DocSystem/razerbladehackintosh) [链接](https://github.com/Mother-FKR/RazerBlade15-Base-Model-Hackintosh_macOS_Big_Sur) | [链接](https://github.com/Mother-FKR/RazerBlade15-Base-Model-Hackintosh_macOS_Big_Sur) | 链接 2 支持`Big Sur`                                         |
| Razer Blade Stealth 雷蛇灵刃潜行版 | [链接](https://github.com/widmonstertony/razer-blade-stealth-hackintosh) [链接](https://github.com/widmonstertony/Razer-Blade-Stealth-2018-Hackintosh) | | i7-8550U / UHD 620 / 2018 款 Mojave 配置（换 BCM94352Z 后全功能） |
| Razer Blade 15 Advanced            | [链接](https://github.com/doanhmaple/Razer-Blade-15-Advanced-2018-Hackintosh) [链接](https://github.com/Errrneist/Hackintosh-Razer-Blade-Advanced) |                                                              | i7-8750H 网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| Razer_Blade_Advanced_early_2019    | [链接](https://github.com/stonevil/Razer_Blade_Advanced_early_2019_Hackintosh) |                                                              | [链接](https://github.com/stonevil/Razer_Blade_Advanced_early_2019_Hackintosh) |
| Razer Blade 17 Pro 2020            | [链接](https://github.com/steelbrain/razer-blade-17-pro-2020-hackintosh) |                                                              |                                                              |
| Razer Blade 16 (2023) | [链接](https://github.com/widmonstertony/Razer-Blade-16-Hackintosh) | | i9-13950HX + RTX 4090 Laptop / macOS Tahoe 26.7.1 / 重新提取核对 2026-12-02 |
| Razer Blade 15 Advanced 2021 (RTX 3070) | [链接](https://github.com/kaminzhi/razer-blade-15-advanced-2021-hackintosh) | | i7-11800H / UHD 8086:9A60 + RTX 3070 10DE:249D / Sequoia 15.8.5 / OC 1.0.9 DEBUG / MacBookPro16,2 / EFI/OC-iGPU 核显 + EFI/OC 独显 / 仅限该型号 |

### Samsung 三星

| 机型名称                        | 发布地址                                                     | 教程地址 | 备注 |
| ------------------------------- | ------------------------------------------------------------ | -------- | ---- |
| Surface-Pro-5-i7-Variant-OC | [链接](https://github.com/bruhmeme1234/Surface-Pro-5-i7-Variant-OC-Hackintosh) |  | OpenCore | i7-7660U | Intel Iris Plus |
| M1707 | [链接](https://github.com/Sanqing678/TIMI-TM1707-Hackintosh) |  | OpenCore | i5-8250U | Intel UHD Graphics |
| Samsung Book 11th (i3-1115G4) | [链接](https://github.com/cost-12/Hackintosh-Samsung-Book-INTEL-CORE-I3-1115G4-11TH) | | OpenCore EFI |
| Motorola MotoBook 60 Pro | [链接](https://github.com/sortedcord/MotoBook60Pro-Hackintosh-EFI) | | Core Ultra 5 225H (Arrow Lake-H) |
| Motorola MotoBook 60 (GT215) | [链接](https://github.com/Oppraty/MotoBook-60-Pro-GT215-Hackintosh) | | Core 5 220H (Arrow Lake-H) |
| Dell Latitude 7430 | [链接](https://github.com/iqsanfm/Dell-Latitude-7430-Hackintosh) [链接](https://github.com/FarelRA/7430-hackintosh) | | i7-1265U / Iris Xe / Tahoe 26.7.1 |
| Dell Latitude 7280 | [链接](https://github.com/amane1234/Latitude-7280-EFI-opencore) | | i5-8250U / UHD 630 / OpenCore |
| Acer Aspire 7 A715-59G | [链接](https://github.com/ZarXD/Acer-Aspire-7-A715-59G-Hackintosh-EFI) | | i5-13420H / Iris Xe + RTX 4050 |
| Lenovo ThinkBook 16p 2025 G6 ADR | [链接](https://github.com/Yangcheng811/ThinkBook-16p-2025-G6-ADR-Hackintosh) | | Ryzen 9 8945HX + RTX 5060 + MT7925 |
| MSI GF63 Thin 10SCSR | [链接](https://github.com/p3perLTU/MSI-GF63-Thin-10SCSR-Hackintosh) | | i5-1035G7 / LSPCON HDMI / Tahoe | [链接](https://github.com/pablo-biasco-411953/gf63-thin-10sc-tahoe-efi) GTX 1650 Max-Q / NullMoth Metal 4 |
| Acer Nitro Lite 16 NL16-71G | [链接](https://github.com/mrgoba5/Acer-Nitro-Lite-16-Hackintosh-Tahoe) | | i7-13620H + RTX 3050 / Tahoe 26 |
| One-Netbook OneNetbook 4 / OneMix 4 | [链接](https://github.com/shengchichill/OneNetbook4-Hackintosh) | | i5-1130G7 / Iris Xe 9A40 |
| ASUS TUF Gaming A15 FA507UU | [链接](https://github.com/Winston-zzx/ASUS-FA507UU-Tahoe-EFI) | | Ryzen 7 8845H + RTX 4050 / Tahoe |
| ASUS FX608JMR | [链接](https://github.com/z1537076810-akks/efi-publish) [链接](https://github.com/czx666d/ASUS-FX608JMR-Hackintosh-Multiboot) | | Hackintosh OpenCore EFI，RTX 5060 Metal / RTL8852CE / Sequoia |
| MECHREVO 无界14 2023（R7-7735H / 680M） | [链接](https://github.com/zhengyun21/MECHREVO-WUJIE-14-2023-R7-7735H-Hackintosh-OpenCore) | | Radeon 680M / AX210 / Sequoia |
| MECHREVO 无界14 Lunar Lake | [链接](https://github.com/EndStarry/Mechrevo-Wujie14-LunarLake-Hackintosh) | | Core Ultra 7 256V / Arc 140V / Tahoe 26.7.3 / AWDL 08 / OC |
| Lenovo Rescuer R720 / Y520 | [链接](https://github.com/happylzyy/Hackintosh-Lenovo-R720) | | OpenCore EFI |
| HUAWEI MateBook 13 (2020) | [链接](https://github.com/yal3ay/MateBook13-2020-Hackintosh) | | i5-10210U / UHD 620 / Sequoia |
| 三星 Samsung NP300E4C           |                                                              |          |      |
| 三星 Samsung NP300E5L           | [链接](https://github.com/bearkfear/SAMSUNG-NP300E5L-HACKINTOSH) |          |      |
| 三星 Samsung NP300E5M           |                                                              |          |      |
| 三星 Samsung NP350U-2B          | [链接](https://github.com/rahmanhadi/EFI-Clover_SAMSUNG-NP350U) |          |      |
| 三星 Samsung NP350XAA-KF3BR     | [链接](https://github.com/augustoperes1/Hackintosh-Essentials-E30-Open-Core) |          |      |
| 三星 Samsung NP900X3L(NT900X3L) | [链接](https://github.com/justiceserv/NT900X3L-Hackintosh)   |          |      |
| Samsung NT350XCR-AD5AS          | [链接](https://github.com/PKRN0/Samsung-NT350XCR-AD5AS-Opencore) |          |      |
| 三星 Samsung NP950XCR-G58A      | [链接](https://github.com/wei756/NT950XCR-G58A-Hackintosh/blob/master/README-en.md) |          |      |
| 三星 Samsung NC10 Plus | [链接](https://github.com/Caipe97/NC10-Plus-Hackintosh) | | Atom N450 / GMA 3150（GMA 950 kext 补丁，QE+CI 44.44fps）/ OS X 10.6 |
| 三星 Samsung Galaxy Book Flex 930QCG | [链接](https://github.com/soul-cat/InterBlackMac) | | i5-1035G4 / Iris Plus / Intel CNVi Wi-Fi + Intel 蓝牙 / VoodooI2C / ForbiddenItlwm / Tahoe / MacBookPro16,2 |
| Samsung Galaxy Book NT750XDA-KF59U | [链接](https://github.com/lshbluesky/Samsung-NT750XDA-KF59U-Hackintosh) | | i5-1135G7 Tiger Lake / Iris Xe G7 / ALC256 / AX201 / Samsung I2C 触控板 / Catalina 10.15.7 – Sonoma 14 / OC 1.0.8 |

### Shinelon 炫龙

| 机型名称                       | 发布地址                                                                                         | 教程地址                                                                                | 备注                                                                                                            |
| ------------------------------ | ------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| 炫龙 A40L-i7                   | [链接](https://github.com/i0Ek3/Hackintosh_4_Hasee_Shinelon_A40L)                                | [链接](https://github.com/i0Ek3/Hackintosh_4_Hasee_Shinelon_A40L/blob/master/README.md) |                                                                                                                 |
| 炫龙 耀 7000                   | [链接](https://github.com/jinmu333/Shinelon_YAO_7000_efi)                                        | [链接](https://github.com/jinmu333/Shinalon_YAO_7000_efi/blob/efi/README.md)            | 准系统型号：同方 GK5CN5X, by @jinmu333                                                                          |
| 炫龙 耀 7000                   | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                        | [链接](https://www.bilibili.com/video/av81263778)                                       | 准系统型号：同方 GK5CN5X, by @kirainmoe                                                                         |
| 炫龙 耀 9000-II                | [链接](https://github.com/kirainmoe/hasee-tongfang-macos)                                        | [链接](https://www.bilibili.com/video/av81263778)                                       | 准系统型号：同方 GK5CN6X                                                                                        |
| 神舟战神 X5<br />炫龙阿尔法 L9 | [链接](https://github.com/Raysamatoken/macOS-HaseeX5-ShinelonL9)                                 |                                                                                         |                                                                                                                 |
| 炫龙毒刺 X6                    | [链接](https://github.com/JS1993/Shinelon-X6-EFI)                                                |                                                                                         |                                                                                                                 |
| 炫龙 T3TI                      | [链接](https://github.com/283330601/shinelon-t3ti-Hackintosh)                                    |                                                                                         | 9750H+1660TI                                                                                                    |
| Shinelon T50TI                 | [链接](https://github.com/LINGJP/Hackintosh-Shinelon-T50TI-EFI)                                  |                                                                                         |                                                                                                                 |
| 炫龙 DC/DD                     | [链接](https://github.com/JoyZgq/EFI-For-CLEVO_W650dd)                                           |                                                                                         | 蓝天 W650dc，蓝天 W650dd                                                                                        |
| 炫龙 DC2/DD2                   | [链接](https://github.com/bavelee/DC2_Hackintosh) [链接](https://github.com/yuedashen88/DC2_EFI) | [链接](https://bavelee.cn/index.php/archives/60/)                                       | 准系统型号：蓝天 NB50/60 TJ1/TK1 <br> yuedashen88 基于大佬 BaveLee 之前的 EFI 的修改版本,修复了 HDMI 热插拔问题 |
| 炫龙 KP3 Plus                  | [链接](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1843619&highlight=%C9%F1%D6%DB)        |                                                                                         | 准系统型号：蓝天 N960TC                                                                                         |

### Toshiba 东芝 

| 机型名称                      | 发布地址                                                     | 教程地址 | 备注 |
| ----------------------------- | ------------------------------------------------------------ | -------- | ---- |
| Toshiba B654L                 | [链接](https://github.com/yxb2018/toshiba-B654L-clover-efi)  |          |      |
| Toshiba L55W C5320            | [链接](https://github.com/martinmenchon/Hackintosh-Toshiba-L55W-C5320) |          |      |
| Toshiba Satellite C805        | [链接](https://github.com/nan1jueze/TOSHIBA-C805-HM76-CLOVER-Hackintosh) |          |      |
| Toshiba L840                  | [链接](https://github.com/dickymuliafiqri/EFI-Toshiba-L840-OC) |          |      |
| Toshiba Satelite Pro L850-1UJ | [链接](https://github.com/soup-bowl/Toshiba-L850-macOS-EFI)  |          |      |
| Dynabook X40-J | [链接](https://github.com/shanthaprasanth/Dynabook-Hackintosh) [链接](https://github.com/shanthaprasanth/Toshiba-Dynabook-Portege-X40-J-Hackintosh) [链接](https://github.com/IMTEKMO/Dynabook-X40-J-Hackintosh-EFI) | | i7-1185G7 / Iris Xe / Tahoe |
| dynabook G83/FP | [luandapipi91](https://github.com/luandapipi91/dynabook-g83fp-10gen-hackintosh-efi) | | i7-10510U / 10代 Comet Lake-U |


### XiaoMi 小米

| 机型名称             | 发布地址                                                                                                                                | 教程地址                                                                                                    | 备注                                                                                                        |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Mi Notebook 14 2020  | [链接](https://github.com/itsdrnoob/Mi-NoteBook-14-Hackintosh) [链接](https://github.com/jonymonejony/Mi-Notebook-14-Hackintosh-Sequoia-15) |                                                                                                              | Intel Core i5-10210U / i3-10110U / Sequoia 15 / OC 1.0.8 DEBUG（未维护，推荐 itsabhishekolkha 版） |
| XiaoMi Air 2019      | [链接](https://github.com/szpinc/Hacintosh_MiBookAir13.3_i5-8250U_with_10.13.5)                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air           | [链接](https://github.com/billhhh/MiAir-Hackintosh)                                                                                     | [链接](https://github.com/billhhh/MiAir-Hackintosh/blob/master/README.md)                                   | XiaoMiAir_i7 7500u                                                                                          |
| XiaoMi Air           | [链接](https://github.com/johnnync13/Xiaomi-Mi-Air)                                                                                     | [链接](https://github.com/johnnync13/Xiaomi-Mi-Air/blob/master/README.md)                                   | 小米 Air                                                                                                    |
| XiaoMi Air           | [链接](https://github.com/ourfor/Mibook-air)                                                                                            | [链接](https://github.com/ourfor/Mibook-air/blob/master/README.md)                                          | 小米 Air                                                                                                    |
| XiaoMi Air           | [链接](https://github.com/whtiehack/XiaoMi-Air)                                                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air           | [链接](https://github.com/johnnync13/Xiaomi-Notebook-Air-6200u)                                                                         | [链接](https://github.com/johnnync13/Xiaomi-Notebook-Air-6200u/blob/master/README.md)                       | 小米 Notebook Air                                                                                           |
| XiaoMi Air           | [链接](https://github.com/whtiehack/XiaoMi-Air)                                                                                         | [链接](https://github.com/whtiehack/XiaoMi-Air/blob/master/README.md)                                       | XiaoMi NoteBook Air                                                                                         |
| XiaoMi Air 1gen      | [链接](https://github.com/johnnync13/Xiaomi-Notebook-Air-1Gen)                                                                          |                                                                                                             |                                                               |
| XiaoMi Air Skylake   | [链接](https://github.com/johnnync13/EFI_XIAOMI_NOTEBOOK_AIR_SKYLAKE)                                                                   | [链接](https://github.com/johnnync13/EFI_XIAOMI_NOTEBOOK_AIR_SKYLAKE/blob/master/README.md)                 |                                                                                                             |
| XiaoMi Air Kabylake  | [链接](https://github.com/jasper-wan/Xiaomi-Air-i5-7200U)                                                                               |                                                                                                             | Xiaomi Notebook Air 13.3 i5-7200U 指纹版                                                                    |
| XiaoMi Gaming        | [链接](https://github.com/johnnync13/XiaomiGaming)                                                                                      |                                                                                                             |                                                                                               |
| XiaoMi Pro 系列      | [链接](https://github.com/daliansky/XiaoMi-Pro/releases)                                                                                | [链接](https://blog.daliansky.net/MacOS-installation-tutorial-XiaoMi-Pro-installation-process-records.html) | 小米 Pro 系列                                                                                               |
| XiaoMi Ruby 15.6    | [链接](https://github.com/Jxh98/XiaoMi-Ruby-15.6-2019) [链接](https://github.com/XenOriginal/XiaoMi-Ruby-15.6-UMA-only) |                                                              | 目前ALC256声卡外放无法驱动<br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) |
| XiaoMi 游戏本 8 代  | [链接](https://github.com/daliansky/XiaoMi-GLP)              |                                                              |                                              |
| XiaoMi Air          | [链接](https://github.com/hevervie/Hackintosh_XIAOMI_AIR-13.3) |                                                              |                 |
| XiaoMi Air           | [链接](https://github.com/wilsonnkwan/Hackintosh-Xiaomi-Air-13.3-2018-Catalina)                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air 13.3      | [链接](https://github.com/teojs/Xiaomi-Air-i7-8550u-EFI)                                                                                |                                                                                                             | i7-8550U                                                                                                    |
| 红米 redmibook mx250 | [链接](https://github.com/ming1234jpi/hackintosh_redmibook)                                                                             |                                                                                                             | i5-8265u、i7-8650u                                                                                          |
| 红米 G               | [链接](https://github.com/Xhichn/Hackbook_Redmi_G)                                                                                      |                                                                                                             |                                                                                                             |
| Redmibook14 增强版   | [链接](https://github.com/haoey/-)                                                                                                      |                                                                                                             |                                                                                                             |
| RedmiBook 14 (i7-12700H) | [链接](https://github.com/lipangza/Hackintosh-RedmiBook14-12700H) | | macOS 26.7.3 Tahoe |
| RedmiBook Pro 14 2024 | [链接](https://github.com/TingFeng121/redmibook-pro14-2024-hackintosh-efi) | | Core Ultra 5 125H / 启动+WiFi+BT 正常 |
| RedmiBook14II | [链接](https://github.com/codeMauguin/RedmiBook14II-i5-1035G1-EFI) | | i5-1035G1 |
| Xiaomi Redmibook 16  | [链接](https://github.com/elishevatavori/Xiaomi-Redmibook-16-Hackintosh)                                                                |                                                                                                             | i7-1065G7                                                                                                   |
| Redmibook 14 XMA1901-AI | [链接](https://github.com/THLIVSQAZ/Redmibook14-XMA1901-AI-OpenCore) |            | i5-8250u|
| 小米RedmiBook16      | [链接](https://github.com/XingKong746/RedmiBook16_I5-1035G1_Hackintosh)                                                                 |                                                                                                             | `i5-1035G1`、`i7-1065G7`也支持RedmiBook14II(因为配置一样)                                                    |
| 小米 RedmiBook 16 2024 (TM2305) | [链接](https://github.com/Mou7s/RedmiBook-16-2024-Hackintosh-EFI) | | i5-13500H / Iris Xe Metal 2 / OpenCore 1.0.8 |
| Redmi G 2020 | [链接](https://github.com/HarmonyHI/RedmiG2020-Hackintosh) | | i5-10200H + GTX 1650 / UHD 630 / Sequoia 15.8.3 + Windows 双系统 |
| Redmi G 2022 | [链接](https://github.com/qukial/RedmiG2022-Hackintosh-EFI) | | i5-12450H + RTX 3050 / OpenCore EFI（仓库仅含 EFI） |
| RedmiBook Pro 15S 2021 (XMA2007-BJ) | [链接](https://github.com/cssn12333/RedmiBook-Pro-15S-2021-Hackintosh) [链接](https://github.com/akwangl/RedmiBook-Pro-15S-hackintosh) [链接](https://github.com/wahaha1024/redmibook-pro15s-hackintosh) | | Ryzen 5 5600H / RTL8852AE / NootedRed 1.2.4 / Sequoia 15.7.5 |
| RedmiBook Pro 14 2022 锐龙版 (6800H) | [链接](https://github.com/wzh4869/RedmiBook-Pro14-2022-Ryzen-Hackintosh) [链接](https://github.com/copws/RedmiBookPro2022-Ryzen-Hackintosh-EFI) | | 680M Metal / 120Hz 内屏 / Tahoe 26.7.2<br />copws 6600H 版：Radeon 660M 魔改核显 kext / Tahoe 26.7 (25G229) |
| RedmiBook Pro 14 2021 锐龙版 (5500U) | [链接](https://github.com/740941097zcy-bot/redmibook-pro-14-5500u-hackintosh) | | Ryzen 5 5500U / Vega 7 / NootedRed / Tahoe 26.7.3 |
| RedmiBook Pro 15 2022 (i5-12450H) | [链接](https://github.com/XingKong746/RedmiBook15Pro22_I5-12450H_Hackintosh) | | i5-12450H / UHD GT1 48EU / RTX 2050 / Sequoia & Tahoe |
| Redmi Book Pro 15 2023 | [链接](https://github.com/Yiozolm/EFI) | | nullarc 原生模式 |
| 小米 Book Pro 14 2022 TM2117 | [链接](https://github.com/duzizoulai/TM2117-Hackintosh) | | i5-1240P / 16GB / 三星 2880×1800 OLED SDC416A 90Hz（GXT7863 触控板）/ Iris Xe 8086:46A6（WhateverXe 0.9.0-s0ix + Graphics 0.4.6 + AMFIAnchor 0.1.2 / Metal 2）/ AX211 ForbiddenItlwm 0.8.0（无 6GHz）/ TGLDmic 0.6.0 / S0ix 睡眠 / OC 1.0.8 / Tahoe 26 / MacBookPro16,1 |

### Intel 英特尔

| 机型名称                                            | 发布地址                                                                                                                           | 教程地址                                                                                                     | 备注                                                |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| Comet-Lake | [链接](https://github.com/adam-za/Comet-Lake-Opencore-EFI) |  | OpenCore | Core I5 |
| Intel N95 | [链接](https://github.com/Awjii/N95-Sonoma-Hackintosh) | | Sonoma / OC 1.0.8 / UHD 核显 |
| AIGO-X99M-D3-MAX | [链接](https://github.com/Sanqing678/AIGO-X99M-D3-MAX-Hackintosh) |  | OpenCore | Xeon |
| Colorful B860M | [链接](https://github.com/Sanqing678/Colorful-B860M-Arrow-Lake-Hackintosh) |  | OpenCore | AMD Radeon RX 6950 |
| Intel DH67GD, DH67BL, <br />DH67CF, DH67CL 系列主板 | [链接](https://github.com/RehabMan/Intel-DH67XX-DSDT-Patch)                                                                        | [链接](https://www.tonymacx86.com/threads/guide-intel-dh67xx-with-hd3000-using-clover-uefi-hotpatch.233257/) | Intel DH67GD, DH67BL, <br />DH67CF, DH67CL 系列主板 |
| JGINYUE-X99M-PLUS-D4 for 26 | [链接](https://github.com/woshinibaba6666/JGINYUE-X99M-PLUS-D4-OpenCore-EFI-for-macOS-26) |  | OpenCore |
| r5235 | [链接](https://github.com/jcreed69/Steam-Deck-MacOS-sequoia-Opencore-EFI-Working) |  | OpenCore |
| ryzen | [链接](https://github.com/mikigal/ryzen-hackintosh) |  | OpenCore | Threadripper |
| OEM-HN-B85 | [链接](https://github.com/Sanqing678/OEM-HN-B85-Hackintosh) |  | OpenCore | Xeon | Intel HD Graphics |
| magicbook-x14 tahoe | [链接](https://github.com/GurLabs/magicbook-x14-hackintosh-tahoe) |  | OpenCore | i5-10210U | Intel UHD Graphics |
| NEC-PC-MKL31CZG4 | [链接](https://github.com/Sanqing678/NEC-PC-MKL31CZG4-Hackintosh) |  | OpenCore | i5-8400T | Intel UHD Graphics |
| Q1HY | [链接](https://github.com/yonzilch/EFI-Q1HY-OpenCore-Hackintosh) |  | OpenCore | AMD Radeon RX 6750 |
| Main Z690 | [链接](https://github.com/adambaylin21/EFI-Hackintosh) |  |  |
| LIFEBOOK U939 | [链接](https://github.com/Acheng-0552/Fujitsu-LIFEBOOK-U939-B-Hackintosh) |  | OpenCore | i5-8265U |
| Surface Pro 3                                       |                                                                                                                                    |                                                                                                              |                                                     |
| Surface Pro 4                                       | [链接](https://github.com/Neil-Steven/SurfacePro4-Hackintosh) [链接](https://github.com/bigsadan/surface-pro-4-hackintosh-10.14.3) [链接](https://github.com/Afanyiyu/surface-pro-4-hackintosh-big-sur) [链接](https://github.com/xiaoliutalk/Surface_Pro_4_Hackintosh) | [链接](https://github.com/Neil-Steven/SurfacePro4-Hackintosh/blob/master/README.md) [链接](https://github.com/Afanyiyu/surface-pro-4-hackintosh-big-sur/blob/master/README.md)                         | surfacePro 4                                        |
| Surface Pro 6                                       | [链接](https://github.com/molie34/Surface-Pro-6-macOS) [链接](https://github.com/stefanospin7/surface-pro-6-hackintosh-tahoe)                                                                             | [教程](https://github.com/molie34/Surface-Pro-6-macOS)                                                       |                                                     |
| Surface Pro 9 | [链接](https://github.com/gavish124/Surface-Pro-9-Hackintosh) | | Iris Xe + patched WhateverXe 0.8.5 / AirportItlwm 尝鲜版 / Tahoe 26.7.1 |
| Surface Pro 11 (Intel) | [链接](https://github.com/SForeKeeper/BigSurf-OSS) | | 120Hz 内屏 + VRR / Tahoe（核显驱动合集 BigSurf） |

### Other 其它

| 机型名称                     | 发布地址                                                                            | 教程地址                                                                     | 备注                                                                                                        |
| ---------------------------- | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| avita liver v-14 |  |  |  |
| Clevo NH50RA | [链接](https://github.com/Tang1124/Clevo-NH50RA-Hackintosh) | | |
| Clevo NH5x/NH70 | [链接](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) | | |
| Clevo P950HR                 | [链接](https://github.com/MegaCookie/Clevo-P950HR-Hackintosh)                       |                                                                              | 蓝天 P950HR，猜的                                                                                           |
| xpfiy | [链接](https://github.com/Thatskycat/opencore-xpfiy) |  | OpenCore |
| erying | [链接](https://github.com/qq91235832-bit/hackintosh-erying) |  | OpenCore |
| Tahoe-Drive-Icons-Pack | [链接](https://github.com/kgp-macPro/Tahoe-Drive-Icons-Pack) |  | OpenCore |
| restore | [链接](https://github.com/supermarsx/opencore-restore) |  | OpenCore |
| Rapid Tool | [链接](https://github.com/JeoJay127/RapidEFI-Tool) |  | OpenCore |
| QuickEFI | [链接](https://github.com/QuickEFI/QuickEFI) | | OpenCore / EFI 配置与引导生成工具（Flutter，Windows x64 + macOS universal） |
| OCE-Build | [链接](https://github.com/Qonfused/OCE-Build) |  | OpenCore |
| Esprimo Q958 | [链接](https://github.com/5T33Z0/Fujitsu-Esprimo-Q958-Hackintosh-OpenCore) |  | OpenCore |
| for B450 | [链接](https://github.com/n4zguu1/Rayzen-dGPU-B450-hackintosh) |  | OpenCore |
| My | [链接](https://github.com/osayko/My-Hackintosh) |  |  |
| Hackintosh-EFI | [链接](https://github.com/kirito489/Hackintosh-EFI) |  |  |
| 火影地狱火 X6                | [链接](https://github.com/gaofeicm/DiYuHuo-X6-MacOS-Mojave-10.14.3-Hackintosh)      |                                                                              |                                                                                                             |
| 火影金刚 GTX                 | [链接](https://github.com/Sherlockouo/Hackintosh)                                   |                                                                              |                                                                                                             |
| Thunderobot 911 Air          | [链接](https://github.com/athlonreg/Thunderobot-911-Air-i7-9750h)                   |                                                                              |                                                                                                             |
| Thunderobot 911 Air2         | [链接](https://github.com/athlonreg/Thunderobot-911-Air-i7-9750h)                   |                                                                              |                                                                                                             |
| 雷神笔记本黑苹果套件         | [链接](https://github.com/athlonreg/Thunderobot-Hackintosh)                         |                                                                              |                                                                                                             |
| Airbook 颜值版 i5 6200u  (Mojave) | [clover版链接](https://github.com/nabaonan/airbook-6200u-efi/tree/master)  [oc版链接](https://github.com/nabaonan/airbook-6200u-efi/tree/oc) | [教程](https://juejin.cn/post/6983945097658253320)  | 网卡推荐：[DW1820A](https://blog.daliansky.net/DW1820A_BCM94350ZAE-driver-inserts-the-correct-posture.html)  OC 0.7.2 系统：10.14.6 |
| Airbook 颜值版 i5 6200u  (Catalina) | [链接](https://github.com/nabaonan/airbook-6200u-efi/tree/catalina) |  | OC: 0.7.2 系统：Catalina 10.15.7 |
| Airbook 颜值版 i5 6200u（BigSur） | [链接](https://github.com/nabaonan/airbook-6200u-efi/tree/bigsur) |  | OC：0.7.2   系统：BigSur 11.5.1 |
| Airbook 颜值版 i5 6200u（Monterey） | [链接](https://github.com/nabaonan/airbook-6200u-efi/tree/monterey) | | OC: 0.7.5  系统:  Monterey12.0.1 及以上 |
| Airbook 颜值版 i5 6200u（Ventura） | [链接](https://github.com/nabaonan/airbook-6200u-efi/tree/ventura) | | OC: 0.8.3  系统: Ventura 13.0及以上 |
| 同方 GI5CN5E                 | [链接](https://github.com/rodgomesc/AVELL-G1513-FOX-7-TONG-FANG-GI5CN5E-HACKINTOSH) |                                                                              |                                                                                                             |
| GPD P2 MAX                   | [链接](https://github.com/Azkali/GPD-P2-MAX-Hackintosh)                             |                                                                              |                                                                                                             |
| 微星准系统 ProBox23          | [链接](https://github.com/Twilightlee/MSI_ProBox23_hackintosh)                      |                                                                              |                                                                                                             |
| MaiBenBen_Damai5             | [链接](https://github.com/jasminebd/MaiBenBen-Damai5)                               |                                                                              | 麦本本-大麦 5                                                                                               |
| TIMI A7S (TM2037)           | [链接](https://github.com/WillisVine/TIMI-A7S-Hackintosh-OpenCore) | | Ryzen 7 5800H / Vega 8（NootedRed）+ RTX 3060 断电 / AX200 / ALC256 layout 11 / OC 1.0.8 |
| Sony VAIO pro13              | [链接](https://github.com/raydoom/hackintosh-sony-vaio-pro13)                       |                                                                              |                                                                                                             |
| Sony VAIO SVS1512X9E/SVS1512X9EB | [链接](https://github.com/huhugh221/Efi-Hackintosh-SVS1512X9E-B-VAIO) | | |
| Sony VAIO Fit 15 (SVE1711) | [链接](https://github.com/Lost-Entrepreneur439/vaio-fit-15-hackintosh) | | i5-3337U / HD 4000 + GT 735M 屏蔽 / BCM43142（Wi-Fi 不可用）/ Catalina 10.15 |
| Terrans Force/Devil Rays DR7 | [链接](https://github.com/Jie2GG/Hackintosh-Devil-Rays-DR7)                         |                                                                              | 未来人类                                                                                                    |
| MONSTER Tulpar T7 V20.1      | [链接](https://github.com/sutsurup/MONSTER-Hackintosh)                              | [链接](https://github.com/sutsurup/MONSTER-Hackintosh/blob/master/README.md) |                                                                                                             |
| 壹号本 OneMix3 Pro           | [链接](https://github.com/lulujyc/OneMix3Pro-OpenCore)                              |                                                                              |                                                                                                             |
| 松下 Let's Note CF-SZ5       | [链接](https://github.com/waldoxhm/Panasonic_CF-SZ5_SZ5PDYVS_hackintosh_EFI)        |                                                                              |                                                                                                             |
| 机械师 F117B1                | [链接](https://github.com/Lusior/F117B-Hackintosh)                                  |                                                                              |                                                                                                             |
| 未来人类 T5                  | [链接](https://github.com/jojo176/TerransForce-T5SKYLAKE-67SH1-Hackintosh-OpenCore) |                                                                              |                                                                                                             |
| 未来人类 X599 初款           | [链接](https://github.com/WarsFeng/P750ZM-Hackintosh)                               |                                                                              | 关联蓝天 P750ZM                                                                                             |
| FUJITSU 富士通 S762          | [链接](https://github.com/hongweizhu163/Hackintosh-EFI-for-FUJITSU-S762)            |                                                                              |                                                                                                             |
| Fujitsu LIFEBOOK U9311/F (FMVU3403) | [链接](https://github.com/ppphp2218/hackintosh-fujitsu-lifebook-u9311) | | i5-1145G7 / Iris Xe 9A49 / **WhateverXe 自编译版 kext 0.8.7（含 HDMI EDID 净化补丁）+ WhateverXe Graphics 0.4.6** / Sequoia 15.8.2 / OC 1.0.5 / MacBookPro15,4 / 外接 HDMI 满屏花色修复（`-wex-hdmi-rgb8`）/ EM7430 蜂窝 + 短信 / NVMe TRIM / 中英双语踩坑档案 |
| 51nb X210 ThinkPad 副厂主板  | [链接](https://github.com/lulujyc/51nb-X210-Hackintosh)                             |                                                                              |                                                                                                             |
| CHUWI Minibook               | [链接](https://github.com/THEDEVIOUS1/CHUWI-MINIBOOK-HACKINTOSH) [链接](https://github.com/maxexcloo/minibook-x-n150-hackintosh)                    |                                                                              |                                                                                                             |
| Chuwi CoreBookX 14 | [链接](https://github.com/weachy/CoreBookX-14-Hackintosh) | | |
| 海尔 Haier Y11C              | [链接](https://github.com/HussainTaj-W/haier-y11c-efi-oc-hackintosh-big-sur)        |                                                                              |                                                                                                             |
| 51nb T70 ThinkPad 副厂主板  | [链接](https://github.com/51nbT70CLOVER/51nb-T70-Hackintosh)                         |                                                                              |                                                                                                             |
| Medion Erazer P7647 | [链接](https://github.com/axemre/OpenCore-Medion-Erazer-P7647) | | |
| Infinix INBook X1 | [链接](https://github.com/devboloji/Infinix-Hackintosh-Guide-Opencore_INBook_X1_XL11_i3-) | | |
| Mechrevo Jiaolon-76Q | [链接](https://github.com/top1Ashier/Mechrevo-Jiaolong-76Q-Hackintosh) | | AMD Ryzen 7 5800h |
| 123123123 | [链接](https://github.com/DonGamer9107/123123123) |  | OpenCore |
| TECNO MEGABOOK K15SDA | [链接](https://github.com/mur44ev/my-awesome-tecno-15sda-amd) | | AMD 平台 / Windows 背光修复 |
| CELSIUS J5012 | [链接](https://github.com/ljzxzxl/fujitsu-celsius-j5012-efi) |  | OpenCore |
| H3C MegaBook 14 | [链接](https://github.com/yuanshuai2017/H3C-MegaBook-Hackintosh) | | Core Ultra 5 228V / Arc 130V Metal 3 / 2.8K 120Hz OLED / Tahoe 26.7.3 |
| Google Pixelbook Go | [链接](https://github.com/FangHaoLin-daxia/PixelbookGo-Hackintosh) [链接](https://github.com/o2606063-cyber/pixelbook-go-macos12-hackintosh) [链接](https://github.com/o2606063-cyber/pixelbook-go-macos26-hackintosh) | | coreboot / EFI14-26 需 OCLP-Mod 修 Wi-Fi |
| Panasonic Let's Note CF-SV1 | [链接](https://github.com/Audrey-cn/sv1-hackintosh) | | i5-1135G7 / Iris Xe 80EU / WhateverXe / Tahoe 26 |
| Microsoft Surface Laptop 4 | [链接](https://github.com/Rulez777/Surface-Laptop-4-Tahoe-Hackintosh) | | Windows 下制作引导，Tahoe / S0ix 补丁 |
| Unowhy Y13 | [链接](https://github.com/3CatSpam/mojave-unowhy-y13) | | Celeron N4120 / UHD 600 / GeminiLake 加速 / Mojave |
| TECNO MEGABOOK T15DA | [链接](https://github.com/Valed01/TECNO-MEGABOOK-T15DA-Hackintosh) | | Ryzen 5 5560U / Vega 7（NootedRed 0.8.10）/ Sequoia 15.6.1 |
| 联想 Yoga Slim 7x（Snapdragon X Elite） | [链接](https://github.com/sqlsec/Snapdragon-Hackintosh) [链接](https://github.com/Humboldt-Zh/Snapdragon-Hackintosh-iCloud-Fix) [链接](https://github.com/iicto/Lenovo-Yoga-Slim-7x-83ED-X1E-macOS27-Hackintosh) [链接](https://github.com/ZoroHasaky/Hackintosh-Latitude-7455) | | 骁龙 X Elite Oryon 12 核 / Adreno X1-85 / UEFI 直启 macOS 27.3（ARM 黑苹果） |
| 玄派玄智星墨影 MetawiseBook (7840H) | [链接](https://github.com/beiqi7/METAPHYUNI-MetawiseBook-7840H-Hackintosh) | | Ryzen 7 7840H / Radeon 780M / Tahoe 26 / OC 1.0.8 |
| 华硕无畏 14 骁龙版 X1407QA | [链接](https://github.com/FlintyLemming/snapdragon-hackintosh-x1) | | 骁龙 X (Adreno X1-85 同源) / macOS 27.3 UEFI 直接启动 |
| 骁龙 8 至尊版平板 | [链接](https://github.com/mccding/Snapdragon8Elite-Hackintosh) | | 骁龙 8 Elite 平板 / macOS 27 原生零转译 Metal |
| Axioo Hype 7 AMD X8 | [链接](https://github.com/ItzNeyruu/hype7amdx8-hackintosh) | | Ryzen 7 6800H / Radeon 680M Metal 3（RembrandtGPU + RBAMDFramebuffer）/ MT7921 / Tahoe 26.7.3 / MacBookPro16,2 |
| Eve V 2017 | [链接](https://github.com/widmonstertony/Eve-V-2017-Hackintosh) | | Core m3-7Y30 / HD 615 / 8GB / 2880×1920 内屏（逻辑 1440×960 60Hz）/ Metal 3 / SecureBootModel=Disabled / OC 1.0.8 / Tahoe 26.7.4 / MacBookPro16,2 |
| Acer Swift 14 AI（骁龙 X Elite） | [链接](https://github.com/zhitongblog/acer-swift14-ai-hackintosh) | | 骁龙 X Elite X1E-78-100 / 32GB / macOS 27 裸机 bring-up（基于 sqlsec/Snapdragon-Hackintosh） |
| Surface X2（骁龙 X2 Elite） | [链接](https://github.com/teyuu5757/Surface-X2-Hackintosh) | | 骁龙 X2 Elite / 纯原生 EL2（XNU 直接跑 EL2，无虚拟机监控器）/ macOS 27 |


#### NVIDIA 机型（笔记本）

| 机型 | 链接 | 显卡 | 备注 |
| --- | --- | --- | --- |
| Legion Y7000P IRX10 | [UNDERDOG07](https://github.com/UNDERDOG07/hackintosh-lenovo-legion-y7000p-irx10) | RTX 5060 | i9-14900HX / Sequoia |
| Lenovo R7000P 2025 | [WuChen33417](https://github.com/WuChen33417/Lenovo-R7000P-2025-Hackintosh-EFI) | RTX 5060 | Ryzen 9 8940HX / Tahoe |
| Y9000P IRX9 | [ndh0408](https://github.com/ndh0408/Hackintosh-Y9000P) | RTX 4060 | i9-14900HX / Sequoia |
| Legion Y7000P IRX10（MT7925+触控板） | [Cube-geometric](https://github.com/Cube-geometric/Hackintosh-Legion-Y7000P-IRX10-EFI-with-MT7925-and-Trackpad) | RTX 5060 | i9-14900HX / MT7925 网卡 + Goodix 触控板 |
| Lenovo Y9000P 2024 | [VerveVertex](https://github.com/VerveVertex/Lenovo-Legion-Y9000P-2024-Hackintosh-EFI) | RTX 4060 | i9-14900HX / 三语 EFI |
| Legion Y9000P 2025 (IAX10H/83F5) | [链接](https://github.com/wsjj-official/EFI-2025Y9000P) | RTX 5070 Ti Laptop | Ultra 9 275HX / Arrow Lake 核显禁用 / BE200 / Sequoia 15.8 + Tahoe 26.7 / 4 份 EFI（78WW+83WW 双 BIOS） |
| Y540-17IRH | [JungyoKim](https://github.com/JungyoKim/Y540-17IRH-TAHOE) | GTX 1660 Ti | Tahoe / NullMoth 驱动构建 |
| Legion Y7000P 2020H | [H-Dynamite](https://github.com/H-Dynamite/Y7000P-2020H-RTX2060-macOS-Sequoia) | RTX 2060 | 独显直连内屏教程 |
| Razer Blade 18 | [jixx-choi](https://github.com/jixx-choi/Razer-Blade-18-2024-Hackintosh) | RTX 4080 | macOS Tahoe |
| Acer Nitro V15 | [ravaloot](https://github.com/ravaloot/Acer-Nitro-V15-Hackintosh) | RTX 4050 | AMD Ryzen / NullMoth 2.5.4 + NMIntelFB / Metal |
| Razer Blade 16 (2023) | [widmonstertony](https://github.com/widmonstertony/Razer-Blade-16-Hackintosh) | RTX 4090 Laptop | i9-13950HX / macOS Tahoe 26.7.1 |
| ROG GU603ZM | [pubglite55](https://github.com/pubglite55/ROG-GU603ZM-Hackintosh) [链接](https://github.com/ARMINCHEN789/Rog-Zephyrus-M16-GU603ZM-Hackintosh) [链接](https://github.com/bo1uo-L/ROG-Zephyrus-M16-GU603ZM-Hackintosh) | RTX 3060 | 幻16 / Sequoia；bo1uo-L：i7-12700H / 独显直连 165Hz / Tahoe 26.7.5 / Metal 4 |
| OMEN 8f06 | [xiaoyizpast](https://github.com/xiaoyizpast/Hackintosh-OMEN-8f06) [Game-5040](https://github.com/Game-5040/hackintosh-hp-8f06-macos26) | RTX 5060 / 5070 | Ryzen 9 9955HX / Tahoe |
| MECHREVO GM5AR5E | [jiangshi27](https://github.com/jiangshi27-source/MECHREVO-JiguangE-SeriesGM5AR5E-macOS15-EFI) | RTX 4050 | i5-12450H / Sequoia |
| Dell G15 5530 | [rodgod-rr](https://github.com/rodgod-rr/Dell-G15-5530-Hackintosh) | RTX 4050 | i5-13450HX / Tahoe |
| Dell G15 5511 | [Wetgoto](https://github.com/Wetgoto/Dell-G15-5511-macOS-15-EFI) | RTX 3060 | i7-11800H / Sequoia |
| Lenovo 3785 (i7-14650HX) | [链接](https://github.com/s17765152890-gif/Hackintosh-2-i7-14650HX-RTX4070TiSUPER) | RTX 4070 Ti SUPER | i7-14650HX / RTX 4070 Ti SUPER / Tahoe 26.7.3 / OC 1.0.9 / AX201 |
| Clevo（i7-14650HX 模具） | [链接](https://github.com/LL-fan/Clevo-i7-14650HX-RTX4070-Hackintosh-EFI) | RTX 4070 | i7-14650HX / RTX 4070 Laptop / Tahoe 26.7.4 / OC 1.0.8 |
| HP Victus 15 fa2xxx | [utsabzz](https://github.com/utsabzz/HP-Victus-15-EFI-Sequoia) | RTX 4050 | Muxless / Sequoia |
| HP Victus 15 fa0xxx | [TrDiTu](https://github.com/TrDiTu/Hackintosh-victus-15-fa0xxx-i7-12650H) [IbadS17](https://github.com/IbadS17/OpenCoreLab) | RTX 3050 Ti | i7-12650H / Tahoe |
| ASUS TUF A14 | [LiamZhaofor](https://github.com/LiamZhaofor/asus-tuf-a14-fa401uu-hackintosh) [链接](https://github.com/tianang051-art/ASUS-FA401UU-Tahoe-EFI) | RTX 4050 | Ryzen 7 8845H / Sequoia + Tahoe 26.7.3（睡眠不可用 / 780M 未驱动） |
| Gigabyte Gaming A16 | [ductruongvu23](https://github.com/ductruongvu23/hackintosh-gigabyte-a16) | RTX 5050 | i7-13620H / Tahoe |
| Acer AN515 | [CGR-MIX](https://github.com/CGR-MIX/AN515-macOS-Tahoe) | RTX | Tahoe |
| MECHREVO 极光X | [YSKeLi](https://github.com/YSKeLi/MECHREVO-JIGUANG-Hackintosh-EFI) | RTX 5060 | i7-13700HX / 混合显卡 |
| MECHREVO 蛟龙 | [gqm321](https://github.com/gqm321/macos15-rtx5070-jiaolong) | RTX 5070 | Ryzen 9 7845HX / MUX / QEMU+裸机 |
| 机械革命翼龙 15 Pro | [链接](https://github.com/edge07cjy-svg/MECHREVO-Yilong-15-Pro-Hackintosh-EFI) | RTX 4060 Laptop | Ryzen 7 8845H / RTX 4060 Laptop 独显直连 / Tahoe 26.7.3（SMBIOS 已脱敏） |
| MSI GF63 Thin 9SCX | [nvsaim](https://github.com/nvsaim/mothbridge-630) | GTX | Muxless / UHD 630 |
| MSI Crosshair 16 HX D14VFKG | [Amanyous](https://github.com/Amanyous/MSI-Crosshair16HX-D14VFKG-EFI) | RTX 4060 Laptop | i7-14700HX / 独显模式（混合未测）/ Tahoe 26.7.3 / MacBookPro16,2 / NullMoth 1401 修改 EFI，睡眠唤醒异常 |
| OEMN15 1082TX | [Shadowjavis](https://github.com/Shadowjavis/OEMN15-1082TX_Hackintosh_EFI) | RTX 2070 | i5-9750H / 暗影精灵5 |
| ROG Strix SCAR17 | [0xJunpeng](https://github.com/0xJunpeng/ROG-Strix-SCAR17-Hackintosh-EFI) | RTX 3060 | i9-12900H / Tahoe / Metal 4 |
| ASUS ROG Strix FX607VJ | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-NOTEBOOK-ASUS-ROG-STRIX-FX607VJ-CORE-5-210H-RTX-3050-20261111-PUBLIC) | RTX 3050 6GB | Core 5 210H / Tahoe |
| Legion Y7000P IRX10（详版） | [xavierbe278](https://github.com/xavierbe278/legion-y7000p-irx10-83nn-hackintosh) | RTX 5060 | i9-14900HX / OC 1.0.9 / 20+ 踩坑 |
| Y7000P IRX10 触控板 | [xavierbe278](https://github.com/xavierbe278/legion-y7000p-irx10-touchpad-voodooi2c) | — | Goodix GXTP5100 + VoodooI2C |
| 雷神猎刃 R15 | [zhouzt0121](https://github.com/zhouzt0121/Hunter-R15-13650HX-Hackintosh-EFI) | RTX 4060 | i7-13650HX / HM770 / 除睡眠外全功能 |
| ASUS TUF FA607PI | [Souitou-iop](https://github.com/Souitou-iop/Hackintosh-FA607PI-Driver) | RTX 4070 | Ryzen 9 7940HX / Tahoe |
| COLORFUL P16 23 (MU5104) | [链接](https://github.com/2484351960-dot/colorful-p16-23-sequoia-efi) | RTX 4060 Laptop | i7-13620H / NullMoth + NullMothSafe 救援入口 / Sequoia 15.8.3 / OC 1.0.9 |
| Legion Pro5 16IRX9 | [Ammarrrrrrr](https://github.com/Ammarrrrrrr/legion-pro5-hackintosh) | RTX 5060 | Sequoia / NullMoth |
| GTX 1650 | [buidi2004](https://github.com/buidi2004/gtx1650-nullmoth-macos) | GTX 1650 | Turing TU117 / AMD Renoir / Sequoia |
| RTX 2070 Super | [soumarcelino](https://github.com/soumarcelino/nvidia-macos-driver-RTX-2070-SUPER) | RTX 2070 Super | NullMoth 驱动适配 |


### 笔记本更多的机型

| 机型名称     | 发布地址                                 | 教程地址 | 备注                                                                  |
| ------------ | ---------------------------------------- | -------- | --------------------------------------------------------------------- |
| **更多机型** | [链接](https://github.com/sqlsec/clover) |          | 引用自：国光之前维护的仓库                                            |
|              | [链接](https://zhih.me/hackintosh/#/)    |          | 底噪出品：**[one-key-hidpi](https://github.com/xzhih/one-key-hidpi)** |

## ARM / Android 平板

| 机型名称 | 发布地址 | 教程地址 | 备注 |
| --- | --- | --- | --- |
| OPPO Pad Mini（OPD2515） | [链接](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) | | SM8845P / Adreno 825 / 8.8" 2.5K 144Hz OLED / macOS 27.3 原生 |
| 一加平板 2 Pro（OPD2413） | [链接](https://github.com/yzddmr6/onepluspad-2pro-macos) | | 骁龙 8 至尊版 / Adreno 830 / macOS 27.3（26C62）/ TurnipMetal |
| 小米平板 8 Pro（piano） | [链接](https://github.com/lenzhang/UniXNU-xiaomipad8pro) | | SM8750 / Adreno 830 / macOS 27.3 k27 EL1 Gunyah |
| 小米平板 6S Pro（sheng） | [链接](https://github.com/UniXNU/UniXNU-sheng) | | SM8550 / Adreno 740 / macOS 27（进行中） |
| 联想小新 Pad Pro GT（TB710FU） | [链接](https://github.com/limingerf/UniXNU-tb710fu) | | SM8650Q-AB / macOS 27 干净 bring-up |
| 一加平板 3 Pro（iceland / OPD2513） | [链接](https://github.com/zhangxucheng018/UniXNU-iceland) | | SM8850P / macOS 27（arm64e） |
| 小米平板 6S Pro（sheng）三系统冷启 | [链接](https://github.com/mccding/UniXNU-xiaomipad6spro) | | SM8550 / macOS 27.3 + Debian + HyperOS 冷启 |
| 一加平板 Pro（caihong / OPD2404） | [链接](https://github.com/breezeczz/UniXNU-caihong) [链接](https://github.com/xin1104/oneplus-pad-pro-macOS) | | SM8650 / Adreno 750 NativeMetal 16 KiB；国行 OPD2404 实机全链路验证（144Hz + USB-C 双外显 + 磁吸键盘手写笔） |
| 三星 Galaxy Tab S8（SM-X700） | [链接](https://github.com/Jakjjeong/UniXNU-gts8wifi) | | 骁龙 8 Gen 2 / macOS 27.3 实验性 |
| 小米平板 5（nabu） | [链接](https://github.com/Lux12138/unixnu-nabu) | | SM8250-AC / Adreno 660 / GitHub Actions 构建 XNU |
| OPPO Pad Mini（OPD2515）iPadOS arm64e | [链接](https://github.com/nansi00/UniXNU-opd2515) | | SM8845P / iPadOS 27 arm64e（UniXNU Format-2） |
| 联想拯救者 Y700 四代（TB322FU） | [链接](https://github.com/miaoyu114514-coder/Y700-macOS) | | SM8750P / 触控·双 USB-C·音频·背光 |
| 小米平板 7 / POCO Pad X1（uke） | [链接](https://github.com/TongHuaQWQ/macOS-ForUke) [链接](https://github.com/TongHuaQWQ/UniXNU-uke-macOS) | | SM7675 / Adreno 732 / 16K macOS 27.3 |
| 小米平板 7S Pro（violin / XRING O1） | [链接](https://github.com/liang1228/UniXNU-violin) | | XRING O1 / UniXNU 移植 |
| 小米平板 6 Max 14（pad6max / yudi） | [链接](https://github.com/a414339491-source/xiaomi-pad6max-macos) | | SM8475 / Adreno 730 / 120Hz / macOS 27.3 |
| 一加平板 4（iceland / SM8850） | [链接](https://github.com/mzakamin-hub/UniXNU-iceland) | | SM8850 / macOS 27.3 |
| 小米平板 6 Pro（liuqin） | [链接](https://github.com/verssionhack/UniXNU-liuqin) | | SM8475 / macOS 27.3 |
| 小米平板 5 Pro Wi-Fi（elish） | [链接](https://github.com/hpadmx/UniXNU-elish) | | SM8250-AC / iPadOS bring-up |
| OPPO Pad Mini（OPD2515）Alor | [链接](https://github.com/Axiang-dev/UniXNU-opd2515) | | SM8845P / UniXNU 板级移植 |
| 小米平板 6 Pro（liuqin）iPadOS | [链接](https://github.com/document97/UniXNU-liuqin) | | SM8475 / iPadOS 移植 |
| 小米平板 5 Pro Wi-Fi（elish）XNU | [链接](https://github.com/elish-XNU/UniXNU-elish) | | SM8250-AC / XNU·iPadOS 17 |
| 联想小新 Pad Pro 12.7 2025（TB375FC） | [链接](https://github.com/liimagination/UniXNU-tb375fc) | | MT6897 / macOS 27.3 Desktop |
| 联想拯救者 Y700 三代（TB321FU） | [链接](https://github.com/Nothing1024/y700-gen3-macos) | | SM8650P / macOS 27.3 arm64e |
| 联想拯救者 Y700 五代（TB323FU） | [链接](https://github.com/juniorWee/y700-gen5-macos) [链接](https://github.com/simonpham/legion-y700-gen5-macos) | | SM8850P / 165Hz / macOS 27.3 |
| 联想拯救者 Y700 四代（TB322FC） | [链接](https://github.com/chenyuhao0628/legion-y700-gen4-macos) | | SM8750P / macOS 27.3 裸机 bring-up |
| 联想拯救者 Y700 四代（TB322FC）26C5035r | [链接](https://github.com/5aaee9/tb322fc-unixnu-macos) | | SM8750P / macOS 27.3（26C5035r） |
| 小米平板 6 Max 14（yudi）UniXNU | [链接](https://github.com/Jones119/UniXNU-yudi) | | SM8475 / Adreno 730 |
| 联想拯救者 Y700 二代（TB320FC） | [链接](https://github.com/epiloguess/UniXNU-asphalt) | | SM8475 / macOS 27.3 |
| 联想小新 Pad Pro GT（TB710FU）双启 | [链接](https://github.com/ZHUYAOXI/tb710fu-dualboot) | | SM8650Q-AB / Android 16 + macOS 27.3 双启 |
| 联想小新 Pad Pro GT 13（TB378FC） | [链接](https://github.com/liub33960-svg/xiaoxin-gt13-tb378fc-macos) | | SM8750P / Adreno 830 / macOS 27.3.1（26C91）原生 + 80 GiB 原厂 ZUXOS 双系统 / TurnipMetal v1.3.0 |
| OPPO Pad 5 Pro（OPD2511） | [链接](https://github.com/qqraise/OPPO-Pad-5-Pro-macOS) | | SM8850P / Adreno 840 / 13.2" 3392×2400 144Hz / macOS 27.3 源码移植（Format 2，零二进制） |
| 小米平板 7 Pro（muyu） | [链接](https://github.com/yehua123-oos/UniXNU-muyu-pad7pro-verynew) | | SM8635 / Adreno 735 / iPadOS 27.0.1 arm64e（Metal 桌面 + Wi-Fi 已验证） |
| 联想拯救者 Y700 一代（TB-9707F） | [链接](https://github.com/Atu12138/UniXNU-tb9707f) | | SM8250-AC 骁龙 870 / iPadOS 17.7.11 / UFS 双系统 128GB 双槽 |
| 华为 MatePad 11（DBY-W09） | [链接](https://github.com/cccccccjz/dby-w09-macos27) | | SM8250 / Adreno 650 / macOS 27.3（离线 bring-up，锁 BL 暂不可刷） |
| Amazon Fire HD 8 2020（onyx） | [链接](https://github.com/frost-1256/onyx-unixnu) | | MT8168 / iOS 16.7.16 / 800×1280 触屏 / microSD 非破坏安装 |

### ARM / Android 平板相关资源

| 机型名称 | 发布地址 | 教程地址 | 备注 |
| --- | --- | --- | --- |
| CrossDarwin / macOS-ForSheng | [链接](https://github.com/CrossDarwin/macOS-ForSheng) | | 小米平板 6S Pro（sheng）macOS 26.5 实测 |
| unixnu-huanmeng（sheng 工作区） | [链接](https://github.com/zus12873/unixnu-huanmeng) | | sheng macOS 27.3 bring-up 文档·脚本·多仓同步 |
| mipad-dp-touch（焦点触控笔） | [链接](https://github.com/InYvn/mipad-dp-touch) | | 小米焦点触控笔 Pro DP-in 触控适配 |
| mipad2mac（笔输入） | [链接](https://github.com/L245T/mipad2mac) | | 小米平板 9 Pro Max DP-in 笔 HID 适配 |
| UniKeys（屏上键盘） | [链接](https://github.com/witheredAd/UniKeys) | | UniXNU iPadOS 风格多点触控屏上键盘 |
| jreey-xiaomipad8pro 构建指南 | [链接](https://github.com/JreeyPang/jreey-xiaomipad8pro-macos27-3) | | 小米平板 8 Pro WSL2 构建原生 macOS 27.3 指南 |
| sheng-macos-cn306-guide（6S Pro 实测） | [链接](https://github.com/YF-97/sheng-macos-cn306-guide) | | 小米平板 6S Pro 国行 12GB macOS 27.3 实测指南 |
| UniXNU（组织主仓库） | [链接](https://github.com/UniXNU/UniXNU) | | ARM 设备 macOS 支持框架 |
| NativeMetal | [链接](https://github.com/UniXNU/NativeMetal) | | Adreno Metal 驱动 |
| AdrenoMetal | [链接](https://github.com/UniXNU/AdrenoMetal) | | Adreno Metal |
| Adreno740 | [链接](https://github.com/UniXNU/Adreno740) | | Adreno 740 |
| uefi-sheng | [链接](https://github.com/UniXNU/uefi-sheng) | | sheng UEFI |
| Ath12kWifi | [链接](https://github.com/UniXNU/Ath12kWifi) | | 高通 Wi-Fi |
| QcomBaseband | [链接](https://github.com/UniXNU/QcomBaseband) | | 高通基带 |
| UniXNU-fuxi | [链接](https://github.com/UniXNU/UniXNU-fuxi) | | fuxi 设备 |
| DarwinBoot | [链接](https://github.com/UniXNU/DarwinBoot) | | 启动 |
| ArmCpu | [链接](https://github.com/UniXNU/ArmCpu) | | ARM CPU |
| GopFramebuffer | [链接](https://github.com/UniXNU/GopFramebuffer) | | GOP 帧缓冲 |
| ArmVirtPlatform | [链接](https://github.com/UniXNU/ArmVirtPlatform) | | ARM 虚拟平台 |

### ARM 单板机

树莓派等 ARM 单板机上的 macOS 项目（非虚拟机，原生运行）：

| 机型名称 | 发布地址 | 教程地址 | 备注 |
| --- | --- | --- | --- |
| Raspberry Pi 5 | [链接](https://github.com/Cam396/ProjectMalum) | | macOS 27.2.1 原生 · VideoCore VII Metal 加速 · Xcode + iPhone 模拟器实测 · ★976 |
| Raspberry Pi 4 | [链接](https://github.com/Inokinoki/xnu-bcm2711-hackintosh) | | XNU (xnu-8796) 移植 · fork 自 xnu-bcm2837 |

### 笔记本相关资源

| **笔记本相关资源**   |                                                |                                                              |                                                              |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
|                      | **hotpatch**                                   |                                                              |                                                              |
| P-little             | [链接](https://github.com/daliansky/P-little)  | `Clover` 部件热修复(hotpatch)                                | 宪武做的一套 ThinkPad 补丁，刚开始上传，请期待               |
| OC-little            | [链接](https://github.com/daliansky/OC-little) | `OpenCore` 部件热修复(hotpatch)                              | 感谢：@宪武                                                  |
|                      | **触摸板**                                     |                                                              |                                                              |
| VoodooI2C-PreRelease |                                                | 触摸设备 DSDT 修补补充                                       | [Bat.bat](https://github.com/williambj1)搞的                 |
| GenI2C               | [链接](https://github.com/williambj1/GenI2C)   | 生成 SSDT 触摸板的热修复补丁(hotpatch)，以便支持`VoodooI2C`  |                                                              |
|                      | **无线网卡**                                   |                                                              |                                                              |
| 推荐无线网卡         | **MiniPCIe** 接口(推荐 BCM4352HMB、DW1510)     | **博通**：BCM94322HM8L、Asus BCM94352、AzureWave AW-CE123H、AzureWave AW-NB290H、DW1510、DW1520、DW1550、 | **高通**：DW1515、DW1705、AR5BHB92、AR5BHB112 AR9285 芯片在 10.14 将不再被支持 |
|                      | **PCIe** 接口                                  | **博通**：BCM94331CD、BCM94322MC、[BCM94360CD](https://hackintosher.taobao.com) | **高通**：AR5BXB72、AR5BXB92、AR5BXB112                      |
|                      | **M.2** 接口                                   | **博通**：BCM94352Z(AE)、DW1560，DW1830<br />BCM94350Z(AE)/[DW1820A](https://hackintosher.taobao.com)<br />BCM94360Z3 / [BCM94360Z4](https://hackintosher.taobao.com) |                                                              |
|                      | **USB** 无线网卡                               | **RealTek 系列**                                                 | [链接](https://github.com/chris1111/Wireless-USB-Adapter-Clover) [链接](https://github.com/chris1111/Wireless-USB-OC-Big-Sur-Adapter) [链接](https://github.com/ozzylac/RTL8852AU-macOS) |

## 台式机

## AMD Ryzen

| **台式**                           | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| AMD Vanilla OpenCore               | [链接](https://github.com/AMD-OSX/AMD_Vanilla)               | [链接](https://blog.csdn.net/qq_43547885/article/details/105687341) | AMD 通用安装补丁                                             |
| AMD Ryzen 安装教程                 | [链接](https://github.com/MrNegativeTW/Ryzen-Hackintosh-Tutorial) [链接](https://github.com/doesprintfwork/Intel-AMD-Hackintosh-Guide) | [链接](https://mtwstudio.gitbook.io/ryzentosh/)              | 适用于`10.12` `10.13` `10.14`                                |
| ASRock B450 Gaming-ITX/ac          | [链接](https://github.com/LemoFire/OpenCore-ASRock-B450-Gaming-ITX-ac) |                                                              |                                                              |
| ASRock B450M Pro4                  | [链接](https://github.com/dr03m/ASRock-B450M-Pro4-USB-Patch) [链接](https://github.com/Dr-Dreams/ASROCK-B450M-PRO4-HACKINTOSH) |                                                              |                                                              |
| ASRock B450M Steel Legend          | [链接](https://github.com/marcustut/Hackintosh)              |                                                              |                                                              |
| ASRock B660M ITX-AC          | [链接](https://github.com/TalkMu/OpenCore-ASRock-B660m-ITX-AC)                                                            |                                                              |                                                              |
| ASRock Fatal1ty B450 Gaming K4     | [链接](https://github.com/X-c0d3/EFI_Opencore_Catalina)      |                                                              |                                                              |
| ASRock H470M ITX                   | [链接](https://github.com/FTWH/asrock-h470m-itx-opencore-i5-10500-RX5700-EFI) |                                                              |                                                              |
| Asrock X399m Taichi                | [链接](https://github.com/cmd2001/X399m-Taichi-Ryzen-Threadripper-2970wx-RX550-Monterey-Opencore) |                                                              | AMD Ryzen Threadripper 2970wx                                |
| ASRock x570M Pro4                  | [链接](https://github.com/kriskbx/ryzentosh)                 |                                                              | RX 5700XT<br />                                              |
| ASRock X570 taichi                 | [链接](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              |                                                              |
| ASRock X570 Phantom Gaming ITX/TB3 | [链接](https://github.com/aluveitie/RyzenMacPro) [链接](https://github.com/radianttap/EFI-ASRock-X570-ITX-iMacPro1-1)<br />[链接](https://github.com/bassrock/opencore-efis) |                                                              | AMD Ryzen 9 3900X<br />Sapphire Radeon RX 5500<br />支持`Big Sur` |
| Asus M5A97                         | [链接](https://github.com/andrerds/efi-big-sur-mb-asus-M5A97) |                                                              | AMD FX6300                                                   |
| Asus Prime A320M-K                 | [链接](https://github.com/ZaRdEc22/Hackintosh-Ryzen-7-EFI) [链接](https://github.com/PawanKumar-Dev/hackintosh-amd)   |                                                              | 链接 2：Ryzen 5 1600 + GTX 1650 (NullMoth 3.2 Metal 3) / Wi-Fi 自恢复 / 15.8.3 |
| Asus ROG STRIX B350-I GAMING       | [链接](https://github.com/vsnotme/B350I-EFI-opencore)        |                                                              |                                                              |
| Asus B350 Plus                     | [链接](https://github.com/mikigal/ryzen-hackintosh) [链接](https://github.com/Salcedoandrew/RYZEN-OPENCORE-0.5.9) |                                                              | AMD Ryzen 7 1700/MSI RX Vega 64                              |
| Asus ROG B450-E                    | [链接](https://github.com/rice512/ROG-STRIX-B450-E-GAMING-OpenCore) |                                                              |                                                              |
| Asus ROG STRIX B450-F              | [链接](https://github.com/nqcshady/rog-strix-b450f-opencore) |                                                              |                                                              |
| Asus ROG Strix B450-F Gaming       | [链接](https://github.com/Mattis-Schulte/hackintosh-catalina) |                                                              |                                                              |
| Asus Prime B450M-A                 | [链接](https://github.com/hwangmin88/macOS-Asus-Prime-B450M-A) |                                                              |                                                              |
| Asus Rog Strix B450-I              | [链接](https://github.com/fuermosi777/hackintosh-asus-b450i-oc) [链接](https://github.com/willza3/macOS-strix-B450i) |                                                              |                                                              |
| Asus ROG Strix B450-I GAMING       | [链接](https://github.com/solosoyfranco/macOS-nVidia-strix-B450i) |                                                              |                                                              |
| Asus TUF B450M                     | [链接](https://github.com/Pai2Chen/OpenCore-Asus-TUF-B450M-Plus-Gaming) [链接](https://github.com/maomingyang1314/MACOS--AMD-3700X-TUFB450-ROG5700XT-) |                                                              |                                                              |
| Asus TUF B450 TUF PRO Gaming       | [链接](https://github.com/maomingyang1314/MACOS--AMD-3700X-TUFB450-ROG5700XT-) |                                                              |                                                              |
| Asus TUF B450-Plus Gaming          | [链接](https://github.com/arg0dev/Ryzen-R7-2700-3800x-macOS-Stable-EFI-Repository) |                                                              |                                                              |
| Asus ROG STRIX B550-A GAMING       | [链接](https://github.com/jerryhan77/asus-strix-b550-a-opencore) |                                                              |                                                              |
| Asus ROG Strix B550-F Gaming       | [链接](https://github.com/FloridaMan7588/MacOS-efi)          |                                                              |                                                              |
| Asus Rog Strix B550i               | [链接](https://github.com/huukhai/hackintosh-rog-b550i) [链接](https://github.com/tahmid-H/Asus-ROG-B550I-EFI) |                                                              |                                                              |
| Asus TUF Gaming B550M-Plus         | [链接](https://github.com/ahmetdereli/Hackintosh-Opencore-Asus-TUF-Gaming-B550M-Plus-WI-FI-RX570) [链接](https://github.com/LuckyDeepSea/Hackintosh-ASUS-TUF-GAMING-B550M-PLUS-WIFI-II-5600X-RX6800XT-OpenCore-EFI) [链接](https://github.com/Purple-CSGO/Hackintosh-OpenCore-B550M-TUF-PLUS-WIFI-MacOS-EFI) 或 [R5-5600-550M-RX6600-6750GRE](https://github.com/goozyshi/RYZENTOSH-5600-550M-RX6600-6750GRE)|                                                              |                                                              |
| GALAX B550M (R5 5600G + RX 6700 XT) | [链接](https://github.com/Budhycc/OpenCore-GALAX-B550M-R5-5600g-RX-6700-XT-Hackintosh) | | 5600G APU + RX 6700 XT / Sequoia |
| Lenovo ThinkCentre M75s Gen 2 | [链接](https://github.com/erico-ngadianto/Lenovo-M75s-Gen2-Hackintosh) | | Ryzen 7 PRO 4750G / Vega 8（NootedRed）/ ALC623 / Sequoia 15.8.5 / OC 1.0.9 / RyzenHV 0.7.8 |
| Asus ROG CROSSHAIR VI HERO         | [链接](https://github.com/YWQBX/RyzenProEFI)                 |                                                              |                                                              |
| Asus Crosshair VIII Hero           | [链接](https://github.com/steeve/ryzentosh)                  |                                                              |                                                              |
| Asus X470 Pro                      | [链接](https://github.com/danielskowronski/BigSur_Hackintosh_on_ASUS_X470-PRO) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-E Gaming       | [链接](https://github.com/ezaul/EFI-Asus-ROG-X570-E)         |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-F Gaming       | [链接](https://github.com/JoHoop/ryzentosh-efi-big-sur)      |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-I              | [链接](https://github.com/ChanceArthur/macOS-EFI-Asus-X570I) |                                                              |                                                              |
| Asus Strix GAMING X570-I           | [链接](https://github.com/reimertz/hackintosh-x570i-3950x) [链接](https://github.com/ChanceArthur/macOS-EFI-Asus-X570I) |                                                              | Ryzen 9 3950x/Reden Vega 64<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| Asus TUF Gaming X570               | [链接](https://github.com/hermanzhaozzzz/My-Opencore-EFI-for-AMD3900X-5700XT-TUF-x570-Hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus TUF X570 Gaming Plus          | [链接](https://github.com/MenschLennart/AsusTUFX570GamingPlusWIFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus PRIME X570-P                  | [链接](https://github.com/buzuddha/ASUS-X570-P-OpenCore-EFI) |                                                              |                                                              |
| Asus B350 Plus                     | [链接](https://github.com/mikigal/ryzen-hackintosh)          |                                                              | MSI GTX 1080 Gaming X                                        |
| Asus M5A97 LE R2.0                 | [链接](https://github.com/pexcn/hackintosh-amd)              |                                                              | AMD FX 6300/NVIDIA GTX 650                                   |
| Biostar Racing x370 gun            | [链接](https://github.com/evertonresende/EFI-BIOSTAR-RACING-X370-GTN-RYZEN5-2600-RX590) |                                                              |                                                              |
| Colorful CVN X570M GAMING PRO V14  | [链接](https://github.com/TroyJim/ryzen-x570-hackintosh)     |                                                              |                                                              |
| Gigabyte AB350 Gaming 1            | [链接](https://github.com/ThatsNiceGuy/ab350-gaming-hack)    |                                                              | AMD Ryzen 5 1600                                             |
| Gigabyte Aorus Pro wifi B450 MITX  | [链接](https://github.com/zarboz/Open-Core-GB-b450)          |                                                              |                                                              |
| Gigabyte B450M DS3H                | [链接](https://github.com/AbhijithGo/Hackintosh-BigSur-11.0.1-EFI) [链接](https://github.com/shivankpal/CatalinaEFI)<br />[链接](https://github.com/ctaetcsh/hackintosh/tree/master/Current-Hackintosh-Desktop) |                                                              |                                                              |
| Gigabyte B450M-S2H                 | [链接](https://github.com/fishaffair/b450m-s2h-catalina)     |                                                              |                                                              |
| Gigabyte B450M Aorus Elite         | [链接](https://github.com/ExodazTH/RyzenHackintosh) [链接](https://github.com/awesometic/hackintosh-gigabyte-x570-aorus-elite) |                                                              |                                                              |
| Gigabyte X399 Aorus Extreme        | [链接](https://github.com/SchmockLord/Hackintosh-Threadripper-1950x-Gigabyte-X399-Aorus-Extreme) |                                                              | Threadripper 1950x@4.0Ghz                                    |
| Gigabyte X399 Aorus Xtreme         | [链接](https://github.com/shahyar/opencore-x399-aorus-xtreme-threadripper) |                                                              |                                                              |
| Gygabyte B550i Aorus Pro AX        | [链接](https://github.com/aleixsr/Ryzentosh) [链接](https://github.com/masbroo69/OpenCore-EFI-for-Gigabyte-B550I-Aorus-Pro-AX)<br />[链接](https://github.com/radianttap/EFI-B550I-Aorus) |                                                              |                                                              |
| Gigabyte X570 I Arous Pro Wifi     | [链接](https://github.com/rexding97/AMD-Hackintosh-OpenCore6.1-EFI) |                                                              |                                                              |
| Gigabyte X570 AORUS PRO            | [链接](https://github.com/simon-fauconnier/ryzen-hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte X570 UD                   | [链接](https://github.com/MrInternauta/EFI_Ryzentosh)        |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte B660M Aorus Pro       | [链接](https://github.com/taruyato/b660m-aorus-pro-ddr4-hackintosh)        |                                                              | 网卡推荐：BCM94360CD |
| MSI B350M MORTAR | [链接](https://github.com/VenenoSix24/MSI-B350M-MORTAR-Hackintosh-OpenCore-EFI) [链接](https://ivyris.top/feature/ocefi.html) | [链接](https://ivyris.top/feature/ocefi.html) | R5 5600 + RX 6750GRE<br />通用 AMD Ryzen + RX Radeon (支持 Navi 2x，其他显卡请替换 WhateverGreen)<br />链接附有详细教程 |
| MSI B450 GAMING PRO CARBON AC      | [链接](https://github.com/jinhaozcp/Hackintosh-Ryzen-MSI-B450-Gaming-Pro-carbon-ac) |                                                              | Ryzen 7 3700X / RX5700                                       |
| MSI B450M MORTAR                   | [链接](https://github.com/harpsword/hackintosh-ryzen)        |                                                              |                                                              |
| MSI B450M-A PRO MAX                | [链接](https://github.com/EraserCN/B450M-Hackintosh)       |                                                              |                                                              |
| MSI B450 TOMAHAWK MAX              | [链接](https://github.com/kasik96/B450-TOMAHAWK-MAX-RYZEN-5-3600-RX-570) [链接](https://github.com/bakedpotato191/ryzentosh)<br />[链接](https://github.com/bilal78619/Ryzen-7-3700x-Opencore-EFI) [链接](https://github.com/bakedpotato191/ryzentosh) |                                                              | Ryzen 5 3600 / RX570<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI B450 Tomahawk Max ATX AM4      | [链接](https://github.com/osx86-ijb/MSI-B450-Tomahawk-Max-Ryzen5-3600-macOS-BigSur) |                                                              |                                                              |
| MSI B350M Gaming Pro               | [链接](https://github.com/nghuunghiaa111/Hackintosh-IMac)    |                                                              | AMD Ryzen 5 1400<br />MSI RX580 8GB Armor                    |
| MSI B450I Gaming Plus AC           | [链接](https://github.com/portrayer/Hackintosh-Ryzen-MSI-B450I) [链接](https://github.com/delbertbeta/macOS-msi-b450i-OC)<br />[链接](https://github.com/Jasonzj/Hackintosh-EFI-Ryzen-MSI-B450I) |                                                              |                                                              |
| MSI B450M Gaming Plus Max          | [链接](https://github.com/lay870/EFI-Big-Sur)                |                                                              |                                                              |
| MSI B450m 迫击炮                   | [链接](https://github.com/heyxiaobai/MSI-B450m-MORTAR-Hackintosh) [链接](https://github.com/Cluas/MSI-b450m-OC) |                                                              | AMD R5 3600x/蓝宝石 RX 570<br />开发分支支持`Big Sur`        |
| MSI B450M Mortar Max               | [链接](https://github.com/VanXNF/Hackintosh-Ryzen-3500X-MSI-B450M-Mortar-MAX) [链接](https://github.com/erhuoL/hackintosh-B450m-mortar-max)<br />[链接](https://github.com/mckarsi/opencore-efi) [链接](https://github.com/vince523/AMD_3A_Hackintosh_EFI)<br />[链接](https://github.com/Whosydd/MSI-B450m-Hackintosh-BigSur) [链接](https://github.com/dhruvanbhalara/b450-msi-mortar-max-hackintosh)<br />[链接](https://github.com/anokic/ryzen-hackintosh) [链接](https://github.com/tomseanmy/BigSur-2600xEFI) |                                                              |                                                              |
| MSI B450M PRO-VDH MAX              |                                                              |                                                              |                                                              |
| MSI B550 A-Pro                     | [链接](https://github.com/Shidil/opencore-5600x-B550)        |                                                              |                                                              |
| MSI MAG B550M MORTAR WIFI          | [链接](https://github.com/ybakime/Hackintosh-Opencore-MAG-MSI--B550M-MORTAR-WIFI-EFI) |                                                              |                                                              |
| MSI X370 Krait Gaming              | [链接](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              | 10.14.6                                                      |
| MSI X370 KRAIT GAMING              | [链接](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              |                                                              |
| MSI X399                           | [链接](https://github.com/lulujyc/MSI-X399-Gaming-Pro-Carbon-AC-1950X-Hackintosh-OpenCore-EFI) |                                                              |                                                              |
| MSI X470 Gaming Pro                | [链接](https://github.com/Przeblysk/MSI_X470_GAMING_PRO_AMD_2700X_NVIDIA_1070Ti_MacOS-High-Sierra) |                                                              | Nvidia 1070Ti 显卡原因安装的是 High-Sierra 10.13.6           |
| MSI X470 Gaming Pro Carbon         | [链接](https://github.com/MaximumQuiet/ryzentosh)            |                                                              |                                                              |
| MSI X470 gaming PRO MAX            | [链接](https://github.com/wokilp/MSI_X470_GAMING_PRO_MAX-AMD-R5-2600-EFI) [链接](https://github.com/Cole987/EFI-MSI-X470-Monterey) |                                                              |                                                              |
| MSI MEG X570 ACE                   |                                                              |                                                              |                                                              |
| MSI MAG X570 TOMAHAWK WIFI         | [链接](https://github.com/theHari08/MSI-MAG-X570-TOMAHAWK-WIFI-Hackintosh) |                                                              |                                                              |
| MSI MPG X570 GAMING PLUS           | [链接](https://github.com/SuperY/OpenCore-EFI-for-MSI-MPG-X570-Gaming-Plus) |                                                              |                                                              |
| Asus ROG Strix B450-F Gaming       | [链接](https://github.com/Desousak/macOS-strix-b450F)        |                                                              |                                                              |
| MS-iCraft B550M WIFI               | [链接](https://github.com/wuwuwu223/Hackintosh-Opencore-MS-iCraft-B550M-WIFI-EFI) |                                                              |                                                              |
| Gigabyte B850 AORUS ELITE WIFI7 ICE + 9950X | [链接](https://github.com/geminigpt2-netizen/Gigabyte-aorus-B850-ryzen-9950x-hackintosh-efi) | | macOS Tahoe / MacPro7,1 / OC 1.0.8 |
| Ryzen 7 7500F + B650M-P | [链接](https://github.com/YiHoooong/7500F-b650m-p-Hackintosh) | | OpenCore EFI |
| Ryzen 7 9800X3D + Asus TUF X670E-PLUS WIFI | [链接](https://github.com/GeekyCoder7/Hackintosh-9800X3D-RTX5080) | | RTX 5080 16GB（NullMoth 3.4.1 Metal）/ MT7922 Wi-Fi 6 + BT + AirDrop / Tahoe 26.7.3 / OC 1.0.9 / MacPro7,1 |
| Ryzen 7 9700X + Radeon RX 9070 XT | [链接](https://github.com/S2340610/hackintosh-9700x-9070xt-efi) | | AM5（MSI）/ RDNA 4 原生 Metal 3 / RTL8125 2.5G / Tahoe 26.6.2 |


## INTEL CPU 系列

### ASRock 华擎

| **台式（部分）**                   | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| ASRock B150M-HDV                   | [链接](https://github.com/Z-fly/ASRock-B150M-HDV-OpenCore-Hackintosh) |                                                              | 原则上支持 6~9 代 Intel 所有 CPU，核显请自行修改。持续更新，类似配置可参考 |
| ASRock deskmini 110                | [链接](https://github.com/suxiaogang/asrock-deskmini-110-hackintosh) |                                                              |                                                              |
| ASRock deskmini 310                | [链接](https://github.com/liminghuang/asrock_deskmini310_hackintosh) [链接](https://github.com/huangyanan/Hackintosh-EFI-for-deskmini-310-dw1820)<br />[链接](https://github.com/vainhope/Hackintosh-Deskmini310-EFI) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| ASRock deskmini H470               | [链接](https://github.com/lugeek/Asrock-Deskmini-H470-Opencore) [链接](https://github.com/SamCsquared/Deskmini-H470-Opencore-EFI) |                                                              |                                                              |
| Asrock deskmini H470m              | [链接](https://github.com/mirkcale/hackintosh_asrock_deskmini_h470) |                                                              |                                                              |
| ASRock B85 Pro4                    | [链接](https://github.com/VidocqH/Hackintosh-EFI-E3-1230v3-RX580) |                                                              | Intel Xeon E3-1230 v3                                        |
| ASRock B360-ITX/ac                 | [链接](https://github.com/jhelgert/hackintosh)               |                                                              |                                                              |
| ASRock B360M-HDV                   | [链接](https://github.com/RealKiro/Hackintosh)               |                                                              |                                                              |
| ASRock B360M Pro4                  | [链接](https://github.com/Joehaivo/hackintosh)               |                                                              |                                                              |
| ASRock Fatal1ty B360M              | [链接](https://github.com/osx86-ijb/ASRock-Fatal1ty-B360M-Performance-macOS-Catalina) |                                                              |                                                              |
| ASRock B365M                       | [链接](https://github.com/punjasin/Opencore-EFI-AsrockB365M) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B365M-ITX                   | [链接](https://github.com/imzhengziyi/ASRock-B365M-ITX-AC-opencore/releases) |                                                              |                                                              |
| ASRock B365M Pro4                  | [链接](https://github.com/andynvt/hackintosh-asrock-b365m-pro4-i7-8700-rx-580) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B460m HDV                   | [链接](https://github.com/aditnanda/EFI-Asrock-B460m-HDV-Core-i5-10400F) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B460M-ITX/AC                | [链接](https://github.com/ansonliao/Asrock-B460m-ITX-AC-OC-EFI) |                                                              |                                                              |
| ASRock B460M Pro4                  | [链接](https://github.com/yrambler2001/Hackintosh-Intel-i5-10600-iGPU-AsRock-B460M-Pro4) |                                                              | i5-10600 / 核显<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASRock B460M Steel Legend          | [链接](https://github.com/ducnm9/Hackintosh-Intel-i5-10400-Asrock-B460M-Steel-Legend) [链接](https://github.com/VictorZheng1010/Hackintosh_EFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B560M-HDV                   | [链接](https://github.com/kreactnative/asrock-b560-hdv-11400-rx-560-big-sur) |                                                              |                                                              |
| ASRock B560M-ITX                   | [链接](https://github.com/yohan8901/ASRock-B560M-ITX-Hackintosh) [链接](https://github.com/jalalabdulaziz/Asrock-B560M-ITX-ac) |                                                              |                                                              |
| ASRock B560 Steel Legend           | [链接](https://github.com/ExodazTH/ASROCK-B560-STEEL-LEGEND-INTEL-CORE-I5-11400-BIG-SUR) [链接](https://github.com/asumi233/Asrock-b560m-steel-6800xt-OC)<br />[链接](https://github.com/uranium81/hackintosh-intel-11th-gen) | [链接](https://github.com/uranium81/hackintosh-intel-11th-gen) | 链接3：i5-11600K+Nvidia Quadro K420                          |
| ASRock H410M-ITX/AC                | [链接](https://github.com/lishican/OpenCore6.4-EFI-AsRock-H410M-ITX-AC-i3-10100-igpu) [链接](https://github.com/vlazhuv/OpenCore-0.6.8-EFI-AsRock-H410M-ITX-AC-10500ES-iGPU) |                                                              |                                                              |
| ASRock H510M-HDV                   | [链接](https://github.com/Vincent3Hsia/ASRock-H510M-HDV-M.2-i5-10400-Hackintosh) |                                                              |                                                              |
| ASRock H61M-S1 Plus                | [链接](https://github.com/SanjayRavindran/HackintoshCatalina-Aug2020) |                                                              |                                                              |
| ASRock X99 Extreme3                | [链接](https://github.com/stefan2225/Asrock-X99-Extreme3-Opencore-Hackintosh) |                                                              |                                                              |
| ASRock X299                        | [链接](https://github.com/mohdropi/EFI-Catalina) [链接](https://github.com/mohdropi/EFI-BigSur) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock X299E-ITX/ac                | [链接](https://github.com/cmd2001/X299e-itx-ac-i9-7960x-RX5500-Monterey-Opencore/tree/master/EFI) |                                                              |                                                              |
| ASRock Z170 Gaming K4              | [链接](https://github.com/olwimo/EFI)                        |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z370M-ITX/ac                | [链接](https://github.com/Yellowpal/ASRock-Z370M-ITX-AC-OpenCore) |                                                              | OpenCore                                                     |
| ASRock Z370 Pro4                   | [链接](https://github.com/athlonreg/ASRock-Z370-Pro4-Hackintosh) [链接](https://github.com/apure123/asrock-z370pro4-hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z390M-ITX/ac                | [链接](https://github.com/chinalichen/ASRock_Z390M_ITX_Clover_EFI) [链接](https://github.com/jjrccop/ASRockZ390M-ITX-acHackintosh) |                                                              |                                                              |
| ASRock Z390M Pro4                  | [链接](https://github.com/XiongMing/ASRock-Z390M-Pro4-EFI)   |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z390 Extreme4 | [链接](https://github.com/teslia/hackintosh-opencore-efi-for-asrock-z390-extreme4) | | OpenCore |
| ASRock Z390 Phantom Gaming itx     | [链接](https://github.com/haiyang1992/Hackintosh-Opencore-Asrock_Z390_Phantom_Gaming_ITX) [链接](https://github.com/icyleaf/EFI-ASRock-Z390-Phantom-Gaming-ITX) [链接](https://github.com/bydavy/EFI-ASRock-Z390-Phantom-Gaming) <br />[链接](https://github.com/kcunanan/Jared-PC/) [链接](https://github.com/befuture/EFI-ASRock-Z390-Phantom-Gaming) [链接](https://github.com/ansonliao/EFI-ASRock-Z390-Phantom-Gaming-ITX) |                                                              | 华擎 Z390 Phantom Gaming itx/ac                              |
| ASRock Z390 Phantom ITX            | [链接](https://github.com/zanderzhng/EFI_Asrock_Z390_Phantom_ITX) [链接](https://github.com/seanzhang98/ASRock-Z390-Phantom-ITX-OpenCore-Hackintosh-2020) |                                                              |                                                              |
| ASRock Z490M ITX/ac                | [链接](https://github.com/Lorys89/ASROCK_Z490M-ITX-AC) [链接](https://github.com/Old-Black-Dog/Hackintosh-ASRock-Z490M-ITX-ac) [链接](https://github.com/huijiewei/ASRock-Z390m-ITX-ac-Opencore)<br />[链接](https://github.com/ruibeard/OpenCore-ASRock-Z490M-ITX-ac) |                                                              |                                                              |
| Asrock Z490M Pro4m                 | [链接](https://github.com/xuanquydsr/z490m-pro4-10700k-hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z490 ITX/TB3                | [链接](https://github.com/kreactnative/EFI-ASRock-Z490-ITX-TB3-RX580) |                                                              |                                                              |
| ASRock Z490 Phantom Gaming ITX/TB3 | [链接](https://github.com/papadiche/10900K-ASRock-Z490-Phantom-Gaming-ITX-TB3-RX-5600-XT) |                                                              |                                                              |
| ASRock Z490 Steel Legend           | [链接](https://github.com/sqlsec/AsRock-Z490-Steel-Legend-i7-10700)[链接](https://github.com/xiaoyaowx/Hackintosh-Z490-ASRock-Steel-Legend-Intel-10700) |                                                              | I7-10700 / 蓝宝石 RX 5600XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASRock Z890I Nova WiFi             | [链接](https://github.com/akinwale/asrock-z890i-nova-wifi-efi) |                                                              |                                                              |
| ASRock Z690 PG Riptide | [链接](https://github.com/YBronst/Asrock-Z690-PG-Riptide) | | i7-12700KF / RX 5700 XT（需 ATI,Adder framebuffer）/ OC + Clover / Tahoe 26.7.4 |
| ASRock B560M | [链接](https://github.com/QuanTrieuPCYT/ASRock-B560M-Pro4_Hackintosh) |  | OpenCore | i9-11900F | AMD Radeon RX 6600 |

### ASUS 华硕

| **台式（部分）**               | 发布地址                                                     | 教程地址 | 备注                                                         |
| ------------------------------ | ------------------------------------------------------------ | -------- | ------------------------------------------------------------ |
| Asus B85 Pro Gamer             | [链接](https://github.com/xl120022/ASUS-B85PG-E3-RX570-MAC10.15) |          | e3-1231v3 / rx570                                            |
| Asus B85MG | [链接](https://github.com/samleong123/i5-4570-B85MG-HD4600-BigSur-Opencore-EFI) | | i5-4570 |
| Asus P8H61-M LX3 | [链接](https://github.com/thincen/H61-i3-3220-GTX650-EFI) | |  |
| Asus P8P67 EVO | [链接](https://github.com/Qraxin/Asus-P8P67-OpenCore-EFI) | | i7-2600k |
| ASUS ROG MAXIMUS Z790 HERO + 14600KF | [链接](https://github.com/ARMINCHEN789/ASUS-ROG-MAXIMUS-Z790-HERO-OpenCore-Hackintosh) | | RX 6900 XT (伪 W6900X) / TB4 / Tahoe 26.7.3 |
| ASUS Chromebox CN62            | [链接](https://github.com/waldoxhm/asus-chromebox-cn62-guado-hackintosh) |          |                                                              |
| ASUS B250M                     | [链接](https://github.com/zsyshuyang/Hackintosh-EFI-For-ASUS-B250M-PLUS-i5-7500-RX580) [链接](https://github.com/laijingwei/CLOVER-EFI) |          |                                                              |
| ASUS PRIME B250M-K | [链接](https://github.com/amervelic/efi-b250m-k) | | |
| Asus EX-B460M-V5 | [链接](https://github.com/anhduong28/ex-b460m-v5-i5-10400-hackintosh) | | |
| Asus Prime H310I-M             | [链接](https://github.com/xLidoni/i3-8100-H310I-Hackintosh_OC) |          |                                                              |
| Asus Prime H310M-F R2.0 | [链接](https://github.com/hanandjun/Hackintosh-Pentium-G5420) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG Strix B360-i          | [链接](https://github.com/jiangwweie/ROG-B360I-EFI) [链接](https://github.com/NEEPUCS/Ausu-ROG-Strix-B360i-HACKINTOSH-OPENCORE-EFI) |          |                                                              |
| Asus TUF B360M-PLUS-S          | [链接](https://github.com/Zerah64/hackintosh_9400f_b360_vega56) [链接](https://github.com/swlfigo/HackintoshEFI) |          ||
| Asus TUF B360M-GAMING-PLUS          | [链接](https://github.com/secretandanon/hackintosh-asus-tuf-B360m-gaming-efi)  |          ||
| ASUS TUF B460M                 | [链接](https://github.com/SmallKi-d/ASUS-B460M-TUF-I5-10500ES-RX5700) [链接](https://github.com/SeanChan0901/ASUS-B460M-TUF-HACKINTOSH-OPENCORE-EFI) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Rog Strix B460-G Gaming   | [链接](https://github.com/huytbt/Hackintosh-Desktop-CometLake-B460G-Board-OpenCore) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus B460m Plus                | [链接](https://github.com/CasperNan/opencore-ASUS-B460m-plus-10400) |          | Intel 10400 / AMD 5500XT<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Asus ROG Strix B460-I          | [链接](https://github.com/jalalabdulaziz/ROG-Strix-B460-I) [链接](https://github.com/intihyan/OC-b460i-strix-i7-10700)<br />[链接](https://github.com/lqsahut/ROG_B460i_Hackintosh) [链接](https://github.com/roederja/asus-rog-strix-b460I-hackintosh) |          | I7-10700 / RX570<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Asus TUF Gaming B460M PLUS        | [链接](https://github.com/Swayyyyy/ASUS-TUF-GAMING-B460M-PLUS-RX570-Hackintosh-Opencore) [链接](https://github.com/lukeckt2/EFI-10400-B560m-TUF-WIFI) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Asus TUF GAMING B460M-PRO | [链接](https://github.com/SourceLink/ASUS-TUF-GAMING-B460M-PRO-RX570-Hackintosh-Opencore) | |  |
| Asus ROG STRIX B560-I GAMING WIFI | [链接](https://github.com/NOXCIS/OpenCore-ROG-B560I) | | |
| Asus TUF Gaming B560M PLUS | [链接](https://github.com/JoveYu/ASUS-TUF-GAMING-B560M-PLUS-WIFI-EFI) [链接](https://github.com/enexis1337/Hackintosh) | | i5-11400F + GTX 950（OCLP） / Monterey / OC 1.0.8 |
| ASUS PRIME H610M-A + i5-12600KF + RX 6800 XT | [链接](https://github.com/MrWater233/Hackintosh-EFI-H610MA-12600KF-AX210-6800XT) | | i5-12600KF / RX 6800 XT (Navi 21) / AX210 / Tahoe 26.7.3 / OC 1.0.8 |
| Dell OptiPlex 3000 (i5-12500/UHD 770) | [链接](https://github.com/tuniren/optiplex-3000-uhd770-hackintosh) | | i5-12500 / UHD 770 / Sequoia 15.8.3 / Metal / HDMI 1080p60 / SSD 脱离 U 盘启动 |
| Asus TUF Gaming B660M PLUS | [链接](https://github.com/Xmingbai/ASUS-TUF-GAMING-B660M-PLUS-Wi-Fi-D4-Hackintosh) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus H110M-C2 MoBo | [链接](https://github.com/mrmac189/OpenCore-H110M-HD530) | |  |
| Asus H170M-PLUS | [链接](https://github.com/riccardo4zan/Opencore-EFI) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus H370i                     | [链接](https://github.com/HuaHuaY/Hackintosh-H370i-Big-Sur-EFI) |          |                                                              |
| Asus ROG STRIX H370-I GAMING | [链接](https://github.com/HuaHuaY/Hackintosh-H370i-Big-Sur-EFI) | | |
| Asus ROG STRIX H370-F GAMING | [链接](https://github.com/ChengYen-Tang/ROG-STRIX-H370-F-GAMING-Hackintosh) | | |
| Asus Sabertooth z87            |             |          |                                                              |
| Asus Z97K 4980HQ               | [链接](https://github.com/efsg/ASUS-Z97K-4980HQ-Hackintosh)  |          | I7-4980HQ                                                    |
| Asus Z170 Deluxe | [链接](https://github.com/kushwavez/asus-z170-deluxe-clover-efi) | |  |
| Asus Z170-P                    | [链接](https://github.com/Sharlion/z170_6700k_hackintosh)    |          | 华硕Z170-P+6700K+RX470                                       |
| Asus Z170-Pro | [链接](https://github.com/DaveC96/HackintoshEFI) | |  |
| Asus Z170i Pro Gaming | [链接](https://github.com/jimpalompa/OpenCore-Asus-Z170i-Pro-Gaming) | | i5-6600K / RX 580 / HD 530 冒充 HD 630 headless / Ventura 13 / SMBIOS iMac18,3 |
| Asus ROG Maximus X Hero Z370   | [链接](https://github.com/RainshawGao/Hackintosh) [链接](https://github.com/Urufu19/EFI-OPENCORE-BIG-SUR-ASUS-z370) |          | Vega 56 <br />网卡推荐：[DW1820A](https://hackintosher.taobao.com) / [BCM94360CD](https://hackintosher.taobao.com) |
| ROG Maximus XI Hero Wi-Fi M11H | [链接](https://github.com/ttdevs/EFI-Z390-ROG-MAXIMUS-XI-HERO-WIFI-i7-8700K) |          |                                                              |
| Asus ROG STRIX H370-I GAMING   | [链接](https://github.com/Autocrit/Asus-ROG-STRIX-H370-I-GAMING-Hackintosh-Guide) [链接](https://github.com/sheva007/H370i_RX580_OC0.6.1) |          | mini-ITX H370 motherboard                                    |
| Asus STRIX Z270-E              | [链接](https://github.com/BradenM/Hackintosh-7700k-R9_390-iGPU) |          | Asus STRIX Z270-E                                            |
| Asus ROG Strix Z270G Gaming    | [链接](https://github.com/marknotton/OpenCore-EFI)           |          |                                                              |
| Asus ROG Strix Z390-E          | [链接](https://github.com/xiedonghang/hackintosh) [链接](https://github.com/lbrdev/asus_z390e_opencore_hackintosh) |          | Intel i9-9900k+UHD630核显                                    |
| ASUS ROG STRIX Z390-E GAMING   | [链接](https://github.com/xinsui01/hackintosh_ASUS_ROG_Z390) [链接](https://github.com/xiedonghang/hackintosh) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ROG Z390-F Gaming | [链接](https://gitee.com/GMYmengyuan/Asus-ROG-STRIX-Z390-F-Gaming-EFI) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z390-I GAMING | [链接](https://github.com/imotoboy/EFI) [链接](https://github.com/iscaswcm/z390i-radeonvii-efi) | | |
| Asus Prime H410M | [链接](https://github.com/laijingwei/OpenCore-EFI) | |  |
| Asus Prime H410M-E | [链接](https://github.com/Erics-Lab/H410M-E-Opencore-0.6.5-EFI) | | |
| Asus Prime Z370-P              |  |          | `强制RGB模式（EDID覆盖）`                                    |
| Asus PRIME Z390                | [链接](https://github.com/dhckdgjs/ASUS-PRIME-Z390-A-HACKINTOSH-Clover-iGPU-with-dGPU-UHD630-RX580) |          | ASUS-PRIME-Z390<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z390-A              | [链接](https://github.com/ErickAgrazal/hackinstosh-efi) [链接](https://github.com/DiZhou92/ROG-STRIX-Z490-G-WIFI-ASUS) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z390-P              | [链接](https://github.com/vastxie/ASUS-PRIME-Z390-P_i5-9600K_RX5500XT) [链接](https://github.com/igarashikenshin/Hackintosh-Asus-Prime-Z390P_i9-9900K_UHD630_DualScreens) <br />[链接](https://github.com/jhihhe/Hackintosh-Asus-Prime-Z390P_i9-9900K_UHD630_OpenCore-0.7.0) |          | i5-9600K + RX5500XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Prime Z390M PLUS          | [链接](https://github.com/Lyrance/ASUS-Prime-Z390M-PLUS-EFI) [链接](https://github.com/LHB6540/Asus-R414-Hackintosh-10.15.7)<br />  |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus TUF Z390-PLUS GAMING (WI-FI) | [链接](https://github.com/zpengcom/opencore-efi) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 AORUS PRO AX | [链接](https://github.com/zxyboy/i9-10850K-Z490-AORUS-PRO-AX) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z490-A              | [链接](https://github.com/yilmazca/intel-i9-10900K-Asus-prime-Z490A-hackintosh) [链接](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) |          | OC: Intel i9-10900K 核显DP<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 A GAMING             | [链接](https://github.com/ngocdoan/hackintosh-z490-A-Gaming-10900k-5700) [链接](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-A Gaming 吹雪 | [链接](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG Here                  | [链接](https://github.com/kreactnative/EFI-z490-rog-hero-XII-10900k-bigSur) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-E          | [链接](https://github.com/taoche/Z490-E-Hackintosh) [链接](https://github.com/CaiMingFang/EFI-AsusZ490-E-i9-10900K-4060Ti-Hackintosh-Tahoe)          |          | i7-10700k + RX5700XT<br />CaiMingFang：i9-10900K + RTX 4060 Ti / Tahoe 26 / NullMoth<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-F GAMING | [链接](https://github.com/ocean-bee/asus-strix-z490f-hackintosh) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIZX Z490I          | [链接](https://github.com/jergoo/Hackintosh-ROG-STRIX-Z490I) |          | OC: i7-10700k + Radeon VII                                   |
| Asus ROG STRIX Z490-G WIFI     | [链接](https://github.com/DiZhou92/ROG-STRIX-Z490-G-WIFI-ASUS) [链接](https://github.com/tienthanght96/Asus-Rog-Z490-G-Hackintosh) [链接](https://github.com/LightFocus/ASUS-ROG-STRIX-Z490G-Hackintosh) |          |                                                              |
| ASUS Z490M Plus   | [链接](https://github.com/stevenliuit/Hackintosh-Intel-i7-10700k-ASUS-Z490m-plus-5500xt)          |          | INTEL® CORE™ i7-10700k + RX5500XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 MAXIMUS XII FORMULA  | [链接](https://github.com/shijij/OSX_EFI_Asus_Z490_MAXIMUS_FORMULA) |          | i7-10700k + RX5700XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus TUF Z490 Plus             | [链接](https://github.com/horphi/Asus-TUF-Z490-Plus) [链接](https://github.com/raofeng/ASUS_TUF_Z490_PLUS_WIFI_EFI) [链接](https://github.com/Pureas7ar/ASUS-TUF-GAMING-Z490-PLUS-Hackintosh-EFI) |          | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG MAXIMUS XIII HERO | [链接](https://github.com/Dave1482/Maximus-XIII-Hero-Z590-11900K-6800XT-OpenCore-EFI-Public) | |  |
| ASUS PRIME Z590-P | [链接](https://github.com/rafaelmaeuer/Asus-Z590-P-Hackintosh) [链接](https://github.com/jesuscastilla/hackintosh-Z590) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)<br />链接 2：i5-11600K + RX 5700 XT |
| ASUS ROG STRIX B760-I + RX 7900 XT | [leolivm](https://github.com/leolivm/ROG-STRIX-B760-I-RX7900XT-EFI) | | i7-13700K / Tahoe 26.7.1 / Vermilion 加速 |
| ASUS ROG STRIX B760-G 小吹雪 | [链接](https://github.com/lvxianchao/hackintosh-efi-asus-rog-strix-b760-g) | | 12-14 代 CPU / I226 有线 / Tahoe 26 / OC 1.0.5 |
| ASUS ROG Z590-A-Gaming-WIFI-II | [链接](https://github.com/cuihairu/ROG-STRIX-Z590-A-i910900K-RX6900XT-Hackintosh) | | i9-10900k + RX6900XT <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ROG STRIX Z690-A GAMING WIFI | [链接](https://github.com/cuihairu/ROG-STRIX-Z690-A-GAMING-WIFI-i513600KF-RX6600XT-Hackintosh) | | i5-13600kF + RX6600XT <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ProArt Z690 CREATOR WIFI | [链接](https://github.com/cuihairu/ProArt-Z690-CREATOR-WIFI-W5700-i912900K-Hackintosh/blob/main/README.md) | | i9-12900K + W5700 <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z690M Plus | [链接](https://github.com/Xmingbai/ASUS-Z690M-PLUS-hackintosh) | |  |
| ASUS TUF GAMING B760M-PLUS WIFI | [链接](https://github.com/cuihairu/TUF-GAMING-B760M-PLUS-WIFI-i714700KF-RX6950XT-Hackintosh) | | i7-14700kF + RX6950XT <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS PRIME Z790 P WIFI D4 | [链接](https://github.com/Fu-Yuxuan-hub/ASUS-PRIME-Z790-P-WIFI-D4-HACKINTOSH) | | |
| ASUS ProArt Z790 CREATOR WIFI | [链接](https://github.com/cuihairu/ProArt-Z790-CREATOR-WIFI-RX6950XT-i914900K-Hackintosh) | | i9-14900k + RX6950XT <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Z890 MAX GAMING WIFI7 | [链接](https://github.com/rodgomesc/hackintosh-z890-gaming-x-wifi7) | |  |
| Asus PRIME Z890M-PLUS WIFI | [链接](https://github.com/WT2072861996/EFI-ASUS-PRIME-Z890M-PLUS-WIFI-CORE-ULTRA-7-265K-open-core1.04) | |  |
| ASUS TUF GAMING Z890-PLUS WIFI | [链接](https://github.com/daliansky/ASUS-TUF-GAMING-Z890-PLUS-WIFI-Hackintosh) | | Core Ultra 7 265K / RTX 3060 (NullMoth 3.4.1) / 原生 TB4 (Z890USB4) / Sequoia 15.8.1 / MacPro7,1 |
| ASUS PRIME Z890-P | [链接](https://github.com/serhiicherepanov/ASUS-PRIME-Z890-P-OPENCORE-EFI) | |  |
| Asus ROG Strix Z890-A Gaming WiFi S | [链接](https://github.com/alucard-dracula/hackintosh-intel-u7-265k-ASUS-ROG-STRIX-Z890-A-GAMING-WIFI-S) | |  |
| Asus X299 PRIME DELUXE II      | [链接](https://github.com/yifan-gu/hackintosh)               |          | i9 7980XE + Radeon VII<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Asus X299                      |      |          |                                                              |
| ASUS WS X299 SAGE/10G | [链接](https://github.com/kgp-macPro/HAO-X299) | | i9-7980XE + Radeon VII / HAO 构建 macOS 27 Golden Gate（实验） |
| Asus ROG STRIX X299-E GAMING   | [链接](https://github.com/Fansaly/X299-STRIX-macOS)          |          | INTEL® CORE™ i7-7800X<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Pro WS C621-64L SAGE | [链接](https://github.com/ENDlezZenith/Hackintosh-Epilogue-Mac-Pro-2019) | | Intel Xeon W-3275M + 2 * AMD Radeon Pro VII交火支持 |
| Asus合集 | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Desktop/ASUS) | |  |
| ASUS EX-B250M-V3 | [链接](https://github.com/kanhuiji100/Hackintosh-ASUS-EX-B250M-V3-i7-7700) | | i7-7700 / HD 630 DVI-D / ALC887 / RTL8111 / Sequoia 15.8.5 / OC 1.0.8 |


### Dell 戴尔

| **台式（部分）**                           | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Dell ChengMing 3980                        | [链接](https://github.com/Triment/efi-hackintosh-chengming3980) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Dell ChengMing 3991                        | [链接](https://github.com/istarmeow/Hackintosh-Dell.ChengMing.3991-OpenCore.0.7.0-macOS.Big.Sur.11.4) |                                                              |                                                              |
| Dell Inspirion 3670                        | [链接](https://github.com/trunglemobiledev/oc_dell_inspiron_3670) |                                                              |                                                              |
| Dell Insprion 3881                         | [链接](https://github.com/H-Duy/Hackintosh-EFI)              |                                                              |                                                              |
| Dell OptiPlex 760                          |                                                              |                                                              |                                                              |
| Dell Optiplex 3046 SFF                     | [链接](https://github.com/JackCHENxx/Dell-Optiplex-3046-MFF-hackintosh-EFI) |                                                              |                                                              |
| Dell OptiPlex 3050                         | [链接](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI) [链接](https://github.com/fgprodigal/Optiplex-3050-EFI-OC)<br />[链接](https://github.com/mxltxt/Dell-OptiPlex-3050-OC-EFI) |                                                              |                                                              |
| Dell OptiPlex 3070                         | [链接](https://github.com/bfrorum10/DELL-3070-MFF-Catalina-10.15.6-OC-0.5.9) [链接](https://github.com/zzkenkashjzz/Dell3070SFF-EFI-OpenCore)<br />[链接](https://github.com/pdff/Hackintosh-Dell-Optiplex3070SFF) [链接](https://github.com/ifantasyw/dell-3070mff-efi) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 3080                         | [链接](https://github.com/ifantasyw/dell-3080mff-efi) [链接](https://github.com/ChunixZ/dell-optiplex-3080mff-opencore) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 5040                         | [链接](https://github.com/PeckishLeopard/OPTIPLEX-5040-Catalina-Big-Sur-EFI) |                                                              |                                                              |
| Dell Optiplex 5060MFF                      | [链接](https://github.com/uouuou/OpenCore_DELL_5060MFF_EFI)  |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 5070mff                      | [链接](https://github.com/WingLim/Dell-Optiplex-5070mff-Hackintosh) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)<br />MicFix:[链接](https://github.com/WingLim/MicFix) |
| Dell OptiPlex 5050 Micro | [链接](https://github.com/5T33Z0/Dell-Optiplex-5050-Micro-OpenCore) | | OC 1.0.9 / macOS 14.7.5~26.x |
| Dell Optiplex 7010                         | [链接](https://github.com/Abbasm234/Dell_Optiplex_7010_Opencore0.6.5_EFI) [链接](https://github.com/karam-araby/dell-optiplex-7010-bigsur-EFI-Open-Core-0.6.6) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 7020 SFF/MT                  | [链接](https://github.com/zearp/OptiHack)                    |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 7040                         | [链接](https://github.com/optiplex-osx/Dell-OptiPlex-7040-Clover-EFI) [链接](https://github.com/monaive/DELL-OptiPlex-7040-Clover) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 7050                         | [链接](https://github.com/kuaima/Dell-OptiPlex-7050-Clover-EFI) [链接](https://github.com/linkev/Dell-Optiplex-7050-Micro-Hackintosh) [链接](https://github.com/danibutnotdani/OptiPlex-7050-Hackintosh) | [链接](https://github.com/linkev/Dell-Optiplex-7050-Micro-Hackintosh) | i7-7700 / HD 630 / Sequoia |
| Dell OptiPlex 7060<br />Dell OptiPlex 7070 | [链接](https://github.com/W-MS/OptiPlex-7060and7070-Catalina) [链接](https://github.com/Jianhua-Wang/DELL-Optiplex-7060-7040-Clover)<br />[链接](https://github.com/webleon/Hackintosh-OptiPlex-7060-MFF) |                                                              | Increase DVMT to 64M `setup_var 0x8DC 0x2` ，不支持 96M 模式，<br />切勿使用 0x3 或在其他型号使用此命令。支持 Catalina。<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell OptiPlex 7060 Micro                   | [链接](https://github.com/binwan-dev/Hackintosh-OC-Dell-Optiplex-7060-Micro) |                                                              |                                                              |
| Dell OptiPlex 7080 MFF                     | [链接](https://github.com/jerryhan77/dell-optiplex-7080mff-opencore) [链接](https://github.com/webleon/Hackintosh-OptiPlex-7080-MT) |                                                              |                                                              |
| Dell OptiPlex 7080 MT                      | [链接](https://github.com/webleon/Hackintosh-OptiPlex-7080-MT) |                                                              |                                                              |
| Dell OptiPlex 7090 Micro                   | [链接](https://github.com/hazur84/Hackintosh-Optiplex7090) |                                                              | i3-10305 / UHD 630 / Ventura 13.7.8 / OC 1.0.8 |
| Dell OptiPlex 9020M                        | [链接](https://github.com/mingcheng/dell-optiplex-9020m-hackintosh) [链接](https://github.com/JimLee1996/Hackintosh_OptiPlex_9020)<br /> [链接](https://github.com/W-MS/OptiPlex-9020-Catalina) [链接](https://github.com/chencaidy/Hackintosh-OC-Optiplex-9020M)<br />[链接](https://github.com/daliansky/Dell-OptiPlex-9020M-Hackintosh) |                                                              | Disable MSR 0xE2 (i.e. cfg lock) `setup_var 0xDA2 0x00`<br /> Increase DVMT to 96M `setup_var 0x263 0x03`<br /> 链接 3 支持 Catalina<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell PowerEdge T30                         | [链接](https://github.com/cstrouse/Dell-PowerEdge-T30-Hackintosh) |                                                              |                                                              |
| Dell Precision 3240                        | [链接](https://github.com/billzhong/dell-precision-3240-compact-hackintosh) [链接](https://github.com/billzhong/dell-precision-3240-compact-hackintosh) |                                                              | i5 10500 / 10600                                             |
| Dell Pricision 3520                        | [链接](https://github.com/sdh0618/Pricision-3520-EFI-Catalina) |                                                              |                                                              |
| Dell Precision T3610                       | [链接](https://github.com/cstrouse/Dell-T3610-Hackintosh)    |                                                              |                                                              |
| Dell Precision T3620                       | [链接](https://github.com/fivestrong/Hackintosh-Dell-Precision-T-3620) |                                                              |                                                              |
| Dell Precision M4800                       | [链接](https://github.com/hansyao/Hackintosh_Monterey_M4800) |                                                              |                                                              |
| Dell Precision 7520                        | [链接](https://github.com/TECHNIKVERBOT/Dell-Precision-7520-OpenCore) |                                                              |                                                              |
| Dell Vostro 3267                           | [链接](https://github.com/Drovosek01/hackintosh_DELL_Vostro_3267_i5-6400/blob/master/docs/ENG/README.md) |                                                              |                                                              |
| Dell Vostro 3669                           | [链接](https://github.com/daliansky/Dell_Vostro_3669_Hackintosh) |                                                              |                                                              |
| Dell Vostro 3470                           | [链接](https://github.com/sunnycityf/Dell-Vostro-3470-OpenCore-EFI) [链接](https://github.com/X15964623340/Dell-Vostro-3470-Hackintosh) |                                                              |                                                              |
| Dell Vostro 3681                           | [链接](https://github.com/wjx0912/dell_3681_hackintosh_opencore) |                                                              | i7-10700 + intel AX210                                       |
| Dell XPS 8940                              | [链接](https://github.com/daniyo27/XPS8940-OpenCore)         |                                                              | 可能也支持 Dell G5 5090 Gaming Desktop<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 8940                              | [链接](https://github.com/LongTaiJun/Dell-XPS-8940-Hackintosh) |                                                              |                                                              |

### Gigabyte 技嘉

| **台式（部分）**                | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Gigabyte GB-BXi5H-4200 系列主板     | [链接](https://github.com/RehabMan/Gigabyte-BRIX-s-DSDT-Patch) | [链接](https://www.tonymacx86.com/threads/guide-gigabyte-brix-using-clover-uefi-gb-bxi5h-4200-gb-bxi5-4570r-gb-bxi7-4770r.261710/) | 技嘉 GB-BXi5H-4200 系列主板                                  |
| Gigabyte B85-HD3                | [链接](https://github.com/lttztt/B85-i5_4590-HACKINTOSH-Clover-EFI) |                                                              | i5-4590 / RX570                                              |
| Gigabyte GA-B85M-D3H            | [链接](https://github.com/zbum/EFI_OC)                       |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Designare | [链接](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z390-DESIGNARE-i9-9900K-32GBRAM-2TBSSD-4TBHDD-RX-580-8GB-WIFI-BCM94360-20261116-PUBLIC) | | i9-9900K / UHD 630 + RX 580 / QuickSync |
| Gigabyte GA-B150-DS3H           | [链接](https://github.com/Mr-he199696/I7-7700-GA-B150-DS3H-RX570) |                                                              |                                                              |
| Gigabyte B150M-VP               | [链接](https://github.com/migftw/Skylake-Hackintosh-Catalina) |                                                              |                                                              |
| Gigabyte B250M-D3H              | [链接](https://github.com/beyondgary/Hackintosh_i5-7500_B250_HD630_EFI) |                                                              |                                                              |
| Gigabyte B365M AORUS            | [链接](https://github.com/BenjaminZWQ001/AORUS-B365M-EFI)          |                                                              |                                                              |
| Gigabyte B360M AORUS PRO        | [链接](https://github.com/liangzhenduo0608/hackintosh-efi) [链接](https://github.com/HoracePeng/hackintosh-b360m-opencore)<br />[链接](https://github.com/FFFFOX/Gigabyte-B360M-Aorus-Pro-Hackintosh-EFI) |                                                              | 备注：链接 2/3 为 OC                                       |
| Gigabyte B360 M AORUS PRO ATX   | [链接](https://github.com/wangwanjie/Gigabyte-B360-EFI)      |                                                              |                                                              |
| Gigabyte B360 AORUS Gaming 3    | [链接](https://github.com/littlegtplr/Hackintosh-Clover-folder-for-Coffee-Lake-builds) |                                                              |                                                              |
| Gigabyte B360M D2V | [链接](https://github.com/Matchas-xiaobin/EFI-B360m_d2v_OpenCore_dvi_uhd630) | | 技嘉B360m，支持DVI输出 |
| Gigabyte B360M D3H              | [链接](https://github.com/laelsirus/GA-B360M-D3H-with-UHD630-iGPU-AMD-dGPU-CLOVER) |                                                              | GA-B360M-D3H                                                 |
| Gigabyte B360M DS3H             | [链接](https://github.com/sqlsec/B360M-DS3H-I5-9600KF-RX580-CLOVER) |                                                              | 国光自用：i5-9600KF RX580                                    |
| Gigabyte B365M Aorus Elite      | [链接](https://github.com/ChuanfengZhang/Gigabyte-B365M-UHD630-Clover) [链接](https://github.com/hookybaby/hackintoshEFI) | [链接](https://www.bugprogrammer.me/2020/05/27/Hackintosh_for_Z490_10900K.html) | Gigabyte B365M i5-9400 UHD630 Clover config<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Gigabyte B460M Aorus Pro        | [链接](https://github.com/dovtuan/Gigabyte-B460M-Aorus-Pro-Hackintosh-Open-Core) [链接](https://github.com/duongnguyensr/opencore-efi)<br />[链接](https://github.com/nhd2106/EFI-Hackintosh-B460M-Aorus-Pro-Core-i5-10400-RX-580-wifi-intel-AX200) |                                                              | i5-10400 / RX570<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B460M-DS3H             | [链接](https://github.com/bangbaew/Gigabyte-B460M-DS3H-Hackintosh) |                                                              | i5-10400 / RX480<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B560M AORUS PRO        | [链接](https://github.com/Vepoe/Gigabyte_B560m_Aorus_Pro-10400-5500xt-EFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B560M AORUS Pro AX |                                                              | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B860M AORUS ELITE WIFI6E ICE | [链接](https://github.com/kreactnative/hackintosh-tahoe-285K-B860M) | |  |
| Gigabyte C246 WU4               | [链接](https://github.com/SeonMe/Gigabyte-C246-WU4-Hackintosh-OC) |                                                              | Intel Xeon E-2278G / Sapphire RX 5500XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Designaire Z390        | [链接](https://github.com/baughmann/designaire-z390-intel-i9-9900k-opencore) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| G1 sniper M7 intel B150M        | [链接](https://github.com/infonekingdom/G1M7)                |                                                              |                                                              |
| Gigabyte H81M-D2 | [链接](https://github.com/cmd2001/GA-H81M-D2-i5_4590-GT730-Opencore-BigSur) | | |
| Gigabyte H110M-H                | [链接](https://github.com/suggested-username/EFI-GIGABYTE-H110M-H-BIGSUR-OPENCORE) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte mdh11ki                | [链接](https://github.com/wtsjw/Gigabyte-mdh11ki-hackinosh-EFI) |                                                              | 也适用于 Gigabyte mdh11hi                                    |
| Gigabyte H110m sh2              | [链接](https://github.com/DMNerd/Hackintosh_EFI)             |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H110M S2HP             | [链接](https://github.com/teodorcucu/Hackintosh-Skilake-GA-H110M-S2HP-EFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H170 HD3               | [链接](https://github.com/yrambler2001/Hackintosh-Intel-Core-i5-6500-Gigabyte-GA-H170-HD3-iGPU-OpenCore) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H310M A 2.0 R1 | [链接](https://github.com/dclive/H310MA20r1) | |  |
| Gigabyte H310M DS2 2.0 | [链接](https://github.com/hid0/efi-oc-hackintosh-coffeelake-i3-9100f) | | |
| Gigabyte H370m D3h              | [链接](https://github.com/ahmedrafayat/OC-EFI-i7-8700)       |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H370 HD3               | [链接](https://github.com/ktg5/H370-HD3-Hackintosh-OC)       |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H410MH                 | [链接](https://github.com/aspisklov/EFI_i3-10100-Gigabyte-H410M-H) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H410M S2H              | [链接](https://github.com/Pass-Ingby/Hackintosh-EFI-Gigabyte-H410M-S2H-i5-10400-iGPU-UHD630-OpenCore-v067) |                                                              |                                                              |
| Gigabyte H470I AORUS PRO AX     | [链接](https://github.com/ljzxzxl/gigabyte-h470i-hackintosh-efi) |                                                              |                                                              |
| Gigabyte X299 Aorus Ultra Gamin | [链接](https://github.com/Inmike02/X299-EFI)                 |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte X299 Designare EX | [链接](https://github.com/Inmike02/X299-EFI) | |  |
| Gigabyte X370N                  | [链接](https://github.com/qinkangdeid/z370n-wifi-hackintosh) |                                                              | Gigabyte Z370N                                               |
| Gigabyte H87M-D3H               | [链接](https://github.com/aqeebimtiaz/EFI-for-Mojave-Hackintosh-Gigabyte-H87M-D3H-i34440-HD4600-8GB) |                                                              |                                                              |
| Gigabyte GA-Z170XP-SLI          | [链接](https://github.com/novseje/ga-z170xp-sli-hackintosh-clover) |                                                              |                                                              |
| Gigabyte Z270X-UD3              | [链接](https://github.com/cfryerdev/efi-opencore-7700K-Z270X-UD3) |                                                              | OpenCore 0.6.0<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z270X-UG               | [链接](https://github.com/icedterminal/ga-z270x-ug)          | [链接](https://github.com/icedterminal/ga-z270x-ug/blob/master/README.md) | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z370N WIFI             | [链接](https://github.com/b166ar/Mac-Mini-Killer) [链接](https://github.com/yangbe/z370n-wifi-vega64) [链接](https://github.com/zhangdongpo/Z370N-Wi-Fi-Hackintosh-EFI)<br />[链接](https://github.com/edenpulse/z370n-i7-8700K-RX5700XT-Odin) [链接](https://github.com/bdragonh/T480S-BIGSUR-EFI) [链接](https://github.com/jimpalompa/OpenCore-Gigabyte-Z370n-Wifi) |                                                              | Mac-Mini-Killer<br />Z370N WIFI VEGA64<br />jimpalompa：i7-8700K + RX 6600 / Sequoia 原生无 OCLP / BIOS F14 需解锁 CFG |
| Gigabyte Z370 HD3               | [链接](https://github.com/Hasodikis/GA-Z370-HD3-Hackitosh-BIG-SUR) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z370 HD3P              | [链接](https://github.com/kinoute/Hack-Z370-HD3P-i5-8400)    |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS             | [链接](https://github.com/cmer/gigabyte-z390-aorus-master-hackintosh) |                                                              | **备注：**<br />如果不是 9900k/9700k/8500/8700k CPU，<br />需要打`Device RTC`补丁<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS ELITE       | [链接](https://github.com/liusming/hackintosh)               |                                                              | I9-9900K/Intel (Z380) HD 630 2G<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Aorus Pro         | [链接](https://github.com/sarkrui/Hackintosh-Z390-Aorus-Pro-9700K-RX580) |                                                              | OpenCore/i7-9700K/蓝宝石 RX580 8G<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS PRO WIFI | [链接](https://github.com/artsbyankit/z390-rtx3060-sequoia-hackintosh) | | i7-9700K + RTX 3060 (NullMoth) / Sequoia |
| i7-12700F + RX 6800 XT | [链接](https://github.com/Unreal-3D/hackintosh-i7-12700f-rx6800xt) | | iMacPro1,1 |
| Gigabyte Z390 AORUS PRO         | [链接](https://pcpartpicker.com/product/L9YLrH/gigabyte-z390-i-aorus-pro-wifi-mini-itx-lga1151-motherboard-z390-i-aorus-pro-wifi) |                                                              | WIFI Mini ITX<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS PRO WIFI    | [链接](https://github.com/shiruken/hackintosh) [链接](https://github.com/FlopRe/hackintosh-Z390-gigabyte-aorus-pro-wifi-OpenCore-9600K-iGPU) |                                                              | i7-9700K + Radeon RX 5700 XT                                 |
| Gigabyte Z390 Master            | [链接](https://github.com/felixyin/clover-z390master-i99900k-rx580-970pro) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS MASTER ATX  | [链接](https://github.com/vmzhivetyev/hackintosh-efi)        |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 DESIGNARE         | [链接](https://github.com/joostiphone/Z390-Hackintosh-Joost) [链接](https://github.com/Mac944/Opencore-i9-9900K-Z390-Designare-RX-6800XT) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 I Aorus Pro WiFi  | [链接](https://github.com/vfalanis/opencore-aorus-z390i-pro-wifi) [链接](https://github.com/WJingC/Gigabyte-Z390-I-Hackintosh-OpenCore) |                                                              |                                                              |
| Gigabyte Z390 M Gaming          | [链接](https://github.com/tspng/gigabyte-z390-m-gaming-hackintosh) |                                                              | 技嘉 Z390m<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 gaming            |                                                              | 小辉自用: i5-9600k RX580 2304sp 矿                           | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Gaming X          | [链接](https://github.com/wqh0109663/Gigabyte-Z390-Gaming-X-Hackintosh) [链接](https://github.com/L0ngxhn/hackintosh-GIGABYTE-Z390-GAMING-X) [链接](https://github.com/raycool/Gigabyte-Z390-Gaming-X-Hackintosh-I7-9700K-SAPPHIRE-5500XT) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 M                 | [链接](https://github.com/xxiaofeng132/Gigabyte-Z390M-Gaming-Hackintosh) |                                                              | 技嘉 Z390m-gaming<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Ultra             | [链接](https://github.com/mrpaulphan/gigabyte-z390-ultra-master-hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390-UD                | [链接](https://github.com/kong-git/Z390-OC-UHD630) [链接](https://github.com/kong-git/Z390-UD-RX580)<br />[链接](https://github.com/shayinqi/Hackintosh-opencore-giga-z390ud-efi-5700xt) |                                                              | OpenCore 核显/RX580 独显<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS ELITE       | [链接](https://github.com/bugprogrammer/hackintosh/tree/Z490-AORUS-ELETE+10900K+RX5700XT) [链接](https://github.com/tuanht/hackintosh-10600k-z490-aorus-elite-5700xt) |                                                              | OC: 10900K+5700XT<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS Pro AX      | [链接](https://github.com/ankanpratik/Gigabyte-Z490-AORUS-Pro-AX-EFI-OpenCore-) [链接](https://github.com/zxyboy/i9-10850K-Z490-AORUS-PRO-AX) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS Master      | [链接](https://github.com/hoangviet/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Aorus-Master) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Aorus Ultra       | [链接](https://github.com/tagyro/Hackintosh_Gigabyte_Z490_Aorus_Ultra) [链接](https://github.com/rayovims/Hackintosh-EFI-Partion) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 UD                | [链接](https://github.com/adrianlungu/OpenCore-Z490-UD-rev-10) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Vision D          | [链接](https://github.com/SchmockLord/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Vision-D) [链接](https://github.com/xiaovie/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Vision-D)<br />[链接](https://github.com/rursache/Hackintosh-i9-10900k-Z490-Vision-G) [链接](https://github.com/eos-alchemist/EFI.Z490.Vision.D) |                                                              | OC: 10900K+Radeon VII<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Vision G          | [链接](https://github.com/georgetree/hackintosh-10700k-Gigabyte-Z490-Vision-g) [链接](https://github.com/samuel21119/Intel-i9-10900-Gigabyte-Z490-Vision-G-Hackintosh)<br />[链接](https://github.com/5T33Z0/Gigabyte-Z490-Vision-G-Hackintosh-OpenCore) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Gaming X          | [链接](https://github.com/weiyien/Hackintosh_GIGABYTE_Z-490_I5-10400) [链接](https://github.com/SwimmingPig/Hackintosh-Intel-i5-10400-Gigabyte-Z490M-Gaming-X) |                                                              | OC:10400+RX5500XT(核显没驱动,另外处理)<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490M Gigabyte Z490 | [链接](https://github.com/Matt-dere/Hackintosh-Intel-i9-10850k-Gigabyte-Z490-AirDrop-AMD-580-IGPU) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490I AORUS ULTRA      | [链接](https://github.com/abing258/z490i-i9-10850k-5500xt)   |                                                              | i9-10850k RX5500XT                                           |
| Gigabyte Z590 Aorus  Master | [链接](https://github.com/Cam396/Aorus-Z590-Master-EFI) | |  |
| Gigabyte Z590 Vision D | [链接](https://github.com/luchina-gabriel/GIGABYTE-Z590-VISION-D-10900K-RX-6900XT) | | |
| Gigabyte Z590 Vision G | [链接](https://github.com/chuihairu/GIGABYTE-Z590-G-i510500-RX5600XT-Hackintosh)| | i510500K + RX5600XT + 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)  |
| Gigabyte Z590M Gaming X | [链接](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z590M-GAMING-X-11900K-ES-QV1K-RX6900XT) | | |
| Gigabyte Z690 Aorus Elite AX | [链接](https://github.com/luchina-gabriel/EFI-GA-Z690-AORUS-ELITE-AX-12900K-RX6900XT) [链接](https://github.com/rursache/Hackintosh-13900k-Z690-AORUS-ELITE-AX-DDR5-AMD-6900XT) | | 链接2为Intel 13900k |
| Gigabyte Z690 Aorus Pro | [链接](https://github.com/kreactnative/Z690-12900K-RX6600XT-DDR5-Monterey) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z690I Aorus | [链接](https://github.com/glekner/Z690I-AORUS-OC-EFI) | | |
| Gigabyte Z690 Gaming X          | [链接](https://github.com/bestplay9384/EFI-GIGABYTE-Z690-Gaming-X-DDR4-12700K-RX5700XT-Hackintosh) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte Z790 Aorus Elite | [链接](https://github.com/Xmingbai/Gigabyte-Z790-Aorus-Elite-13900KF-hackintosh) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z790 Aorus Elite AX | [链接](https://github.com/domiey/Gigabyte-Z790-Aorus-EliteAX-i9-14900K-RX6800XT-OpenCore-Hackintosh) | | i9-14900K + RX 6800 XT / Tahoe 26.7.3 |
| Gigabyte Z790 Aorus Master | [链接](https://github.com/casstsai/13900k-z790-aorus-master) | | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| Z890M AORUS ELITE WIFI7 ICE | [链接](https://github.com/7HE-W0R1D/Hackintosh-Z890M) [链接](https://github.com/kreactnative/hackintosh-tahoe-z890m-270k-plus) | |  |
| Gigabyte Z77P D3                | [链接](https://github.com/cloverkits/GA-Z77P-D3-EFI)         |                                                              | GA-Z77P-D3                                                   |
| Gigabyte Z77X D3H               | [链接](https://github.com/nickw444/opencore-efi)             |                                                              |                                                              |
| Gigabyte GA-Z77X-DS3            | [链接](https://github.com/tdyn2000/GIGA-Z77X-DS3-Catalina-EFI) |                                                              |                                                              |
| Gigabyte Z97n WiFi              | [链接](https://github.com/POP3UR/EFI-Opencore-z97n-Big-Sur)  |                                                              |                                                              |
| Gigabyte Z97 D3H                | [链接](https://github.com/betteray/OpenCore-EFI-Actions) |                                                              | GIGABYTE Z97n WiFi                                           |
| Gigabyte Z97X Gaming 5          | [链接](https://github.com/amogh-w/Hackintosh-4790K-Z97X-GTX-960) [链接](https://github.com/maximum-maxness/Z97MX-Gaming-5-4790K-Hackintosh) |                                                              |                                                              |
| Gigabyte 合集                   | [链接](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Desktop/GIGABYTE) |                                                              |                                                              |
| Gigabyte GA-B250M-DS3H | [链接](https://github.com/lshbluesky/OC-GA-B250M-DS3H-Hackintosh) | | OC 1.0.8 / macOS 15.8.5 Sequoia |
| Gigabyte Z87P-D3 | [链接](https://github.com/orion-a13/hackintosh-z87p-d3-rx580) | | Xeon E3-1231 v3 / RX 580 / MacPro7,1 / Sonoma 14 稳定 → Tahoe 26 升级要点 / OC 1.0.8 |

### HP 惠普

| **台式（部分）**             | 发布地址                                                     | 教程地址 | 备注              |
| ---------------------------- | ------------------------------------------------------------ | -------- | ----------------- |
| HP 288 Pro G5 | [链接](https://github.com/liuqqqhuan/HP-288PRO-G5-EFI) |  |  |
| HP Compaq Pro 4300           | [链接](https://github.com/ichelash/HP4300EFI)                |          |                   |
| HP EliteDesk 400 G1 DM       |                                                              |          |                   |
| HP Pro c640 (Dratini) | [链接](https://github.com/yangjinhao2024/hp-pro-c640-hackintosh) | | i5-10310U / UHD 620 / Sonoma 14.8.3 / Chromebook 改装 |
| HP EliteDesk 800 G1 DM/USDT  |                                                              |          |                   |
| HP EliteDesk 800 G2          | [链接](https://github.com/taitran91095/HP800-G2-Mini-OpenCore) [链接](https://github.com/impulse/OpenCore-EliteDesk-800-G2SFF) |          |                   |
| HP EliteDesk 800 G2 DM       | [链接](https://github.com/randyzhong/HP-EliteDesk-800-G2-DM-Hackintosh) |          |                   |
| HP EliteDesk 800 G2 Tower PC | [链接](https://github.com/sakoula/HP-EliteDesk-800-G2-6700)  |          | i7-6700 (Skylake) |
| HP EliteDesk 800 G3          | [链接](https://github.com/lavjamanxd/hp-elitedesk-g3-hackintosh) |          |                   |
| HP EliteDesk 800 G3 DM       | [链接](https://github.com/randyzhong/OS-X-HP-EliteDesk-800-G3-DM-Clover) |          |                   |
| HP EliteDesk 800 G3 Mini     | [链接](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W) [链接](https://github.com/MkaliezZ/HP-EliteDesk-800-G3-Mini-Hackintosh-EFI-Sequoia) |          |                   |
| HP EliteDesk 800 G4 DM       | [链接](https://github.com/jerry31279/HP-EliteDesk-800-G4-DM-35W-RX560) [链接](https://github.com/cmalf/HP-EliteDesk-800-G4-G5-Hackintosh) [链接](https://github.com/lizanyang3/hp-800-g4-dm-opencore) |          | i7-8700 级别 CFL/CFLR，G4/G5 DM 35W/65W 通用 EFI（Sonoma→Sequoia 15.5） |
| HP EliteDesk 800 G4 Mini     | [链接](https://github.com/itskaizad/Elitedesk-800-G4-Hackintosh) [链接](https://github.com/Shadowghost/elitedesk-800-g4-mini-macos-efi) |          |                   |
| HP EliteDesk 800 G5 Mini     | [链接](https://github.com/Haveacry/OpenCore_HP-EliteDesk-800-G5-DM) [链接](https://github.com/m-zaw/HP-EliteDesk-800-G5-Mini-Hackintosh) |          |                   |
| HP Elite Slice               | [链接](https://github.com/demon3434/Hackintosh-EFI-HP_Elite_Slice)                                                                         |      | 网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com)    |
| HP Hamar-powered PC | [链接](https://github.com/QuanTrieuPCYT/HPHamar_Hackintosh) | | |
| HP Omen 30L                                     | [链接](https://github.com/ethlocker/hp_omen_30L_big_sur_hackintosh) |                                                              | CPU: Core i9-10000k Comet lake<br />AMD Radeon RX 580        |
| Hp Prodesk 400G2 DM          | [链接](https://github.com/july929/Hackintosh-Hp-Prodesk-400G2-DM-EFI) |          |                   |
| HP Prodesk 400 G4 MT         |                                                              |          |                   |
| HP Prodesk 400 G6            | [链接](https://github.com/duccnv-1684/OC_HP_Prodesk_400_G6)  |          |                   |
| HP ProDesk 480 G4            | [链接](https://github.com/SummerEmber/HP-ProDesk-480-G4)     |          |                   |
| HP 255 G7 | [链接](https://github.com/Bebrokbelok/OpenCore-Hackintosh-HP-255-G7) | | Ryzen 5 3500U |
| HP Prodesk 600 G1 DM         | [链接](https://github.com/ZqinKing/EFI-HP-ProDesk-600-G1-DM) [链接](https://github.com/Mr-Zhang-1/600G1-DM-BigSur-OC) |          |                   |
| HP Prodesk 600 G1 SFF        | [链接](https://github.com/kidddjh/HP-Prodesk-600-G1-SFF)     |          |                   |
| HP ProDesk 600 G2 DM         | [链接](https://github.com/wcjxixi/HP-ProDesk-600G2-DM-Hackintosh) [链接](https://github.com/ningye2012/HP-600G2-DM-Hackintosh) |          |                   |
| HP Prodesk 600 G3 | [链接](https://github.com/omriberchman/HP-prodesk-600-G3-Hackintosh-EFI-OpenCore-) | | |
| HP ProDesk 600 G4            |                                                              |          |                   |
| HP Z420                      | [链接](https://github.com/yansheng1003/Hackintosh) [链接](https://github.com/joepool/Hackintosh-HP-Z420-OpenCore) |          | E5 1650v2         |
| HP ProDesk 680 G3 Mt         | [链接](https://github.com/ivan19871002/HP-ProDeks-680-G3-MT-Hackintosh)	|		|		|
| HP Z600 Workstation          |                                                              |          | Mac-Mini-Killer   |
| HP Z620 Workstation          | [链接](https://github.com/d4vinder/HP-Z620-Hackintosh-macOS-Catalina) [链接](https://github.com/mokiii/HP-Z620-Hackintosh-macOS_10.13-10.15) |          |                   |
| HP ZBook G1	|[链接](https://github.com/bangmaple/HP-ZBook-G1-OpenCore)	|		|		|
| HP EliteBook 850G3	|[链接](https://github.com/lucasrequile/OCEliteBook850G3)	|		|		|
| HP Z230 SFF Workstation	|[链接](https://github.com/keczejo/HP-Z230-Hackintosh)	|		|		|
| HP ZHAN 99 Pro G1 MT         | [链接](https://github.com/Z-fly/HP-ZHAN-99-Pro-G1-MT-Hackintosh) |          | UHD630            |
| HP Z2 G5 SFF | [链接](https://github.com/zjpyb/HP-Z2-G5-SFF-Hackintosh) | | QTB3 ES 10C/20T / UHD 630 无输出 / Radeon Pro WX 4100 / ALC222 alcid=12 / BCM94360Z4 / Sonoma 14.8.9 / OC 1.0.8 / iMac20,2 |

### Intel 英特尔

| **台式（部分）**          | 发布地址                                                                                                                                                                         | 教程地址                                                                                                                          | 备注                                            |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| Intel NUC 5、6、7、8 系列 | [链接](https://github.com/RehabMan/Intel-NUC-DSDT-Patch)                                                                                                                         | [链接](https://www.tonymacx86.com/threads/guide-intel-kaby-lake-nuc7-using-clover-uefi-nuc7i7bnh-nuc7i5bnk-nuc7i3bnh-etc.261711/) | mini 主机                                       |
| **NUC9QNX** | [链接](https://github.com/daliansky/Intel-NUC9-Hackintosh) | [链接](https://item.taobao.com/item.htm?id=732931461537) [链接](https://blog.daliansky.net/Intel-NUC9-Hackintosh-and-macOS-Sonoma-Installation-Tutorial.html) | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| NUC5I5RYH                 | [链接](https://github.com/rangerwill/nuc5i5ryh-hackintosh-efi-catalina-10.15.7)                                                                                                  |                                                                                                                                   |                                                 |
| NUC6I5SYH                 | [链接](https://github.com/AnhTu6610/EFI-intel-nuc6i5syh)                                                                                                                         |                                                                                                                                   |                                                 |
| NUC8-BEH/BEK            | [链接](https://github.com/Lorys89/Intel-NUC8-Hackintosh) [链接](https://github.com/HaloRage/nuc8-hackintosh-efi) [链接](https://github.com/ZGCONG/NUC8ixBEx-Hackintosh-macOS26)                                                                                                                                                         |                                                                                                                                 | 链接 3 为 NUC8i3/i5/i7BEK/BEH + BCM94360CS2 / Tahoe / OC 1.0.8 |
| NUC8I5BEH                 | [链接](https://github.com/dongyubin/nuc8i5beh) [链接](https://github.com/csrutil/NUC8I5BEH)                                                                                      | [链接](https://chengxuxiaohei.cn/mac-anzhuang.html) [链接](https://osy.gitbook.io/hac-mini-guide/)                                |                                                 |
| NUC8i5BEK                 | [链接](https://github.com/Hyejeongdd/NUC8i5BEK-Hackintosh) [链接](https://github.com/Radahn93/NUC8i5BEK-Hackintosh) |                                                                                                                                   |                                                 |
| NUC8i7BEH                 | [链接](https://github.com/sarkrui/NUC8i7BEH-Hackintosh-Build) [链接](https://github.com/wilsonnkwan/Hackintosh-NUC8i7BEH-Catalina) [链接](https://github.com/honglov3/NUC8I7BEH) | [链接](https://osy.gitbook.io/hac-mini-guide/)                                                                                    | 链接 3 为`OC`                                   |
| NUC9I7QNX            | [链接](https://github.com/bemble/Hackintosh-NUC9I7QNX-OpenCore)                                                                                                                                                         |                                                                                                                                 |                                        |
| NUC9i9QNX Ghost Canyon | [链接](https://github.com/ayushere/NUC9-Hackintosh-Tahoe) | | Tahoe 26.7.3 / OC 1.0.9 / MacPro7,1 / ForbiddenItlwm |
| NUC7i7BNH                 | [链接](https://github.com/calebchow9/Intel-NUC7i7BNH-Hackintosh)                                                                                                                 |                                                                                                                                   |                                                 |
| NUC7i5BEK                 | [链接](https://github.com/331296441/NUC7i5BEK)                                                                                                                                   |                                                                                                                                   |                                                 |
| NUC10i7/i5/i3             | [链接](https://github.com/mbarbierato/Intel-NUC10i3FNK) [链接](https://github.com/HawkysCC/Hackintosh-NUC10i7) [链接](https://github.com/nuc-hackintosh/nuc10-efi)<br />[链接](https://github.com/hackintosh-efi/intel-nuc10)            |                                                                                                                                   | 支持 BigSur<br />链接 2 支持最新的 AirportItlwm |
| H610 | [链接](https://github.com/cuihairu/H610-i5-12400F-RX5600XT-Hackintosh) | | i5-12400F + RX5600XT + Intel AX210 |
| Intel NUC13VYKi5 | [链接](https://github.com/bfykk/NUC13) | | i5-1340P / macOS Tahoe / OC 1.0.8 / SMBIOS iMac20,2 |
| NUC8i7HVK (Hades Canyon) | [链接](https://github.com/Baio1977/Intel-NUC8i7HN) | | i7-8809G / HD 630 + RX Vega M GH 4GB / Intel 8265 / ALC700 / 2×Thunderbolt / Tahoe & Sequoia / Tahoe 需 MyKextInstaller 恢复音频 |
| NUC11PAHi7 | [链接](https://github.com/XM-LEES/Intel-NUC11PAHi7-Hackintosh) | | i7-1165G7 / Iris Xe 96EU / WhateverXe HW decode / Tahoe 26.7.1 / OC 1.0.9 |
| Nucintosh (NUC 通用) | [链接](https://github.com/zearp/Nucintosh) | | Intel NUC 通用 EFI 合集 / OC 1.0.8 |

### Lenovo 联想

| **台式（部分）**                           | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| 联想 Lenovo 启天 M415-D339                 | [链接](https://github.com/static-host/Hackintosh-OpenCore)   |                                                              |                                                              |
| 联想 Lenovo 启天 M420-D046(C)              | [链接](https://github.com/crysehillmes/Hackintosh-Lenovo-M420-D046-C) [链接](https://github.com/july929/Lenovo-QiTian-M420-i3-8100-UHD630-OpenCore-EFI) | [链接](https://github.com/crysehillmes/Hackintosh-Lenovo-M420-D046-C/blob/main/README.cn.md) |                                                              |
| Lenovo TianQi M420                         | [链接](https://github.com/july929/Lenovo-QiTian-M420-i3-8100-UHD630-OpenCore-EFI) |                                                              |                                                              |
| 联想启天M425-N050 | [链接](https://github.com/bpefei/Lenovo-QiTian-M425-N050-OpenCore-EFI) | | |
| Lenovo 天逸 510S                           | [链接](https://github.com/274860460/lenovo-510s-i5-9400_HUD630_Hackintosh_EFI) |                                                              | i5-9400 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo 天逸 510S Mini                      | [链接](https://github.com/daliansky/Lenovo-TianYi-510S-Mini-Hackintosh) |                                                              | 联想天逸 510S Mini 小主机<br />小兵自用，长期维护<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Ideacenter A340 | [链接](https://github.com/comp-labs/macOS-Kexts-for-Lenovo-Ideacenter-A340) | |  |
| Lenovo ThinkCentre M4500q                  | [链接](https://github.com/samawong/hackintosh-clover-configure-for-lenovo-m4500q-n000-model) |                                                              |                                                              |
| Lenovo ThinkCentre M710Q                   | [链接](https://github.com/daliansky/Lenovo-M710Q-Hackintosh) |                                                              | 小兵自用，长期维护<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M720Q                   | [链接](https://github.com/fronttang/Lenovo-ThinkCentre-M720Q-Hackintosh) [链接](https://github.com/tobagin/m720q-OpenCore-Catalina/)<br />[链接](https://github.com/revunix/ThinkCentre-M720Q) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre e 73                    | [链接](https://github.com/riku2015/Efi-files-for-lenovo-e73) |                                                              |                                                              |
| Lenovo M73 Tiny                            | [链接](https://github.com/rehandalal/m73-tiny-hackintosh) [链接](https://github.com/yingw/Lenovo-ThinkCentre-M73-Tiny-Hackintosh)<br />[链接](https://github.com/SakuraiLH/Thinkcentre-m73-hackintosh-OPENCORE-EFI) |                                                              |                                                              |
| Lenovo ThinkCentre M93p Tiny               | [链接](https://github.com/mingcheng/lenovo-thinkcentre-m93p-hackintosh) [链接](https://github.com/SummerEmber/Lenovo-ThinkCentre-M93p-Tiny)<br />[链接](https://github.com/julioalvarezrd/ThinkCentre-M93p-Tiny-BigSur) [链接](https://github.com/riverLethe9/Thinkcentre-m93p-Tiny-EFI) |                                                              |                                                              |
| Lenovo Thinkcentre M910x                   | [链接](https://github.com/ylen0l/Hackintosh-Lenovo-Thinkcentre-M910x-OpenCore-Efi) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M920X | [链接](https://github.com/immwind/m920x-efi) [链接](https://github.com/asablue65/Lenovo-M920X-Tiny) | | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M900 SFF | [链接](https://github.com/caturskitkat/M900SFF-Hackintosh-OpenCore) | | Kaby Lake iGPU 伪装 (iMac18,1) / Tahoe 26.7.3 / OC 1.0.9 / AX210 |
| Lenovo ThinkStation P320 Tiny              | [链接](https://github.com/chencaidy/Hackintosh-OC-Lenovo-P320-Tiny) [链接](https://github.com/jonnnnnny/P320-QQLT-EFI) |                                                              |                                                              |
| Lenovo ThinkStation P340 Tiny | [链接](https://github.com/juebanlin/P340_Tiny_Opencore_EFI) | | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Thinkcentre M920q                   | [链接](https://github.com/yuppiesnotzhuhao/Lenovo_M920Q_Hackintosh_Bigsur_OC) |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Thinkpad P1 <br />MobileWorkStation | [链接](https://github.com/p455555555/Thinkpad-P1-EFI)        |                                                              | 网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo B360                                | [链接](https://github.com/ThrRip/OpenCore-EFI-Lenovo-B360-i5-8400) |                                                              | RX5500XT<br />                                               |
| Lenovo ThinkCentre E96 | [链接](https://github.com/mcyaas/ThinkCentre-E96-hackintosh) | | i5-8400 / UHD 630 HDMI 转 DVI / B360 联想 313A / Sequoia 15.8.2 / OC 1.0.8 |
| Lenovo v410z                               | [链接](https://github.com/harriedgemusic/macOS_Catalina_Lenovo_v410z_CLOVER_EFI) |                                                              | |
| Lenovo Thinkpad T450/T450s	|[链接](https://github.com/racka98/Lenovo-Thinkpad-T450-T450s-Hackintosh-Guide-Opencore)	|		|		|



## Minisforum 铭凡

| **台式（部分）** | 发布地址 | 教程地址 | 备注 |
| ---------------- | -------- | -------- | ---- |
| minisforum B550 | [链接](https://github.com/daliansky/minisforum-Elitemini-B550-Hackintosh) |  | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| **minisforum HX80G / HX90G** | [链接](https://github.com/daliansky/minisforum-HX90G-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum NAG6              | [链接](https://github.com/daliansky/minisforum-NAG6-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum U820              | [链接](https://github.com/daliansky/minisforum-u820-hackintosh) [链接](https://github.com/quietseek/Minisforum-U820-Hackintosh-EFI) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| minisforum UM480XT           | [链接](https://github.com/daliansky/minisforum-UM480XT-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum UM560XT           | [链接](https://github.com/daliansky/minisforum-UM560XT-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum UM580D/UM590      | 链接                                                         |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |

### MSI 微星

| **台式（部分）**                                  | 发布地址                                                     | 教程地址                                                     | 备注                                                         |
| ------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| MSI B250M-E                                       | [链接](https://github.com/rakiy/Hackintosh_MSI_B250M_EFI)    |                                                              |                                                              |
| MSI B760M BOMBER DDR4 | [链接](https://github.com/mingyang2009/b760m-13400f-hackintosh-tahoe) | | i5-13400F / RX 6650 XT / Tahoe |
| MSI MPG Z390 Gaming Plus | [链接](https://github.com/skippydream/MSI-Z390-Gaming-Plus-Hackintosh-EFI) [链接](https://github.com/anonymous-writer/MSI-MPG-Z390-GAMING-PLUS-OC) | | i7-9700 / RX 580 / Tahoe 26.7.2 / MacPro7,1 |
| MSI B250 GAMING PRO CARBON                        | [链接](https://github.com/AurelienAudero/i5-7400-EFI-by-Aure) |                                                              |                                                              |
| MSI B250M MORTAR                                  | [链接](https://github.com/SummerEmber/MSI-B250M-MORTAR)      |                                                              |                                                              |
| MSI B360                                          | [链接](https://github.com/SuperNG6/MSI-b360-10.14.4-EFI)     |                                                              | 也适用于<br />MAG Z390 TOMAHAWK <br />(MS-7B18)<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI B360M Bazooka                                 | [链接](https://github.com/ririxidev/B360-macOS)              |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M MORTAR                                  | [链接](https://github.com/andot/MSI-B360M-MORTAR-IMACPRO-EFI) [链接](https://github.com/ZzzM/Hackintosh-MSI-B360M-MORTAR) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M i3-8100/rx570                           | [链接](https://github.com/shm007g/hackintosh-msi-b360m-i3-8100-rx570) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M MORTAR                                  | [链接](https://github.com/GeQ1an/MSI-B360M-MORTAR-HACKINTOSH-OPENCORE-EFI) [链接](https://github.com/CeuiLiSA/Opencore-EFI) | [链接](https://github.com/GeQ1an/MSI-B360M-MORTAR-HACKINTOSH-OPENCORE-EFI/blob/master/README.md) | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B365M Pro-VDH                                 | [链接](https://github.com/suggested-username/MSI-B365M-PRO-VDH-OPENCORE-HACKINTOSH) |                                                              |                                                              |
| MSI B460I GAMING EDGE WIFI                        | [链接](https://github.com/zhaxingyu/MSI-B460i-Hackintosh)    |                                                              |                                                              |
| MSI B460M MORTAR                                  | [链接](https://github.com/fpfeng/Hackintosh-10400-B460M-MORTAR) <br/>[链接](https://github.com/josways/B460M-MORTAR) <br />[链接](https://github.com/cheneyxx/Hackintosh-10400-B460M-MORTAR) |                                                              | I5-10400 / RX560 <br/> I5-10400 / RX550<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI MAG B560M MORTAR WIF                          | [链接](https://github.com/sqlsec/MSI-MAG-B560M-MORTAR-i7-10700) [链接](https://github.com/zipplike/MSI-B560M-MORTAR-i5-10400-RTX5050-Hackintosh-EFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI MAG B660M MORTAR                              | [链接](https://github.com/yzchan/MSI-MAG-B660M-MORTAR-DDR4-12600K-EFI) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MAG B660M MORTAR WIFI DDR4                        | [链接](https://github.com/abc408880155/12490F-MSI-B660M-D4-WIFI-MORTAR-RX6600-EFI) [链接](https://github.com/zemise/12490F-MSI-B660-MORTAR-WiFi-RX6600-EFI-OC) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)<br />zemise 版：Tahoe 26.7.3 (25G342) / 12490F + RX 6600 / AX211 + BCM94360CD |
| MSI PRO B660M-A WIFI                              | [链接](https://github.com/laggykiller/Hackintosh_MSI_B660M-A_WIFI_DDR4) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI H270 GAMING M3                                | [链接](https://github.com/basett1/OPENCORE-EFI-MSI-H270-GC-TITAN-RIDGE) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI H410M-A PRO                                   | [链接](https://github.com/goomadao/MSI-H410M-A-PRO-OpenCore-EFI) [链接](https://github.com/jkimieck/MSI440_CATALINA) |                                                              |                                                              |
| MSI H410M-PRO-VH                                  | [链接](https://github.com/Abhinavcs7/EFI-For-MSI-H41OM-PRO---VH-MacOS-big-sur-) |                                                              | i3-10100                                                     |
| MSI H410M BOMBER                                  | [链接](https://github.com/dakezi/i3-10100-MSI-H410M-BOOMER-UHD630-Hackintosh-EFI) |                                                              | i3-10100                                                     |
| MSI H61-P31/W8                                    | [链接](https://github.com/rahmanhadi/EFI-CLOVER_MSI-H61)     |                                                              |                                                              |
| MSI H81M-IE35                                     | [链接](https://github.com/MoeGuoH/EFI-MSI-H81M-IE35)         |                                                              |                                                              |
| MSI H270 GAMING M3 + Thunderbolt 3 GC Titan Ridge | [链接](https://github.com/basett1/OPENCORE-EFI-MSI-H270-GC-TITAN-RIDGE) |                                                              |                                                              |
| MSI X99A Sli Plus                                 | [链接](https://github.com/gemini64/opencore-msi-x99a)        |                                                              |                                                              |
| MSI Z270 PC-MATE                                  |                                                              |                                                              |                                                              |
| MSI Z370-A                                        | [链接](https://github.com/daliansky/Z370-Hackintosh)<br />[链接](https://github.com/FrostMiKu/msi-z370-hackintosh) | [链接](https://github.com/daliansky/Z370-Hackintosh)         | 小兵自用，长期维护<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z370 OC Gaming                                | [链接](https://github.com/FrostMiKu/msi-z370-hackintosh)     |                                                              | LTS                                                          |
| MSI Z370m mortar                                  | [链接](https://github.com/JackyCZJ/Z370M-MORTAR-I7-9700K-M9PEG-CLOVER) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI Z370-TOMAHAWK                                 | [链接](https://github.com/luffythink/Hackintosh-EFI)         | [链接](https://github.com/luffythink/Hackintosh-EFI/blob/master/README.md) | clover 稳定版 and oc 版<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z390-A PRO                                    | [链接](https://github.com/filipac/Working-EFI-OpenCore-0.6.5-MSI-Z390PRO) |                                                              |                                                              |
| MSI Z390-Gaming-EDGE-AC                           | [链接](https://github.com/fnoopv/MSI-Z390-Gaming-Edge-AC_OC) |                                                              | 微星 MPG-Z390-Gaming-Edge-ac OpenCore EFI<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z390i Gaming EDGE AC                          | [链接](https://github.com/mojo2012/hackintosh-efi)           |                                                              |                                                              |
| MSI Z390i                                         | [链接](https://github.com/GaryOAO/MSI-Z390i-hackintosh-clover) |                                                              |                                                              |
| MSI Z390 gaming pro carbon                        | [链接](https://github.com/cangzhang/efi-for-9700k-msi-z390-gaming-pro-carbon) [链接](https://github.com/XXCoreRangerX/Hackintosh-Z390-9700K) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI MAG Z390 TOMAHAWK                             | [链接](https://github.com/xushuduo/MSI_Z390_TOMAHAWK_I5-9600K_HACKINTOSH_OPENCORE_EFI) [链接](https://github.com/eamonzzz/EFI-Z390-TOMAHAWK-RX590) |                                                              | MSI MAG Z390 TOMAHAWK + i5-9600K + RX590 HACKINTOSH OPENCORE EFI<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI MEG Z490 ACE                                  | [链接](https://github.com/kreactnative/z490-ace-10700k-catalina) [链接](https://github.com/kreactnative/EFI-z490-ace-10700k-bigSur) |                                                              | 链接 1 为 catalina，链接 2 为 Big Sur<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI MAG Z490 TOMAHAWK                             | [链接](https://github.com/Dir3Rav3n/MSI-MAG-Z490-TOMAHAWK-i7-10700-OpenCore-) [链接](https://github.com/Baio1977/MSI-MAG-Z490-Tomahawk-UHD630) |                                                              | i7-10700 / RX580<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490-A PRO                                    | [链接](https://github.com/evling2020/OpenCore) [链接](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75) | [链接](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75/blob/main/README.md) | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)<br />显卡：蓝宝石 RX 6600XT<br />链接 2：5500XT+10600KF，核显未作测试 支持了 Ventura Beta |
| MSI Z490M Gaming Edge                             | [链接](https://github.com/redcweed/z490)                     |                                                              | Intel i7-10700 / XFX RX590<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490 Gaming Plus                              | [链接](https://github.com/Flop88/opencore) [链接](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75) |                                                              | i5-10400f / RX550<br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490i Unify                                   | [链接](https://github.com/kingwood77/MSI-Z490i-Unify-Hackintosh) [链接](https://github.com/wjz304/Hackintosh-EFI-MSI-Z490i-Unify)<br />[链接](https://github.com/diskerror/EFI) |                                                              | i5-10400 / RX580                                             |
| MSI Z490 S01                                      | [链接](https://github.com/jdjxk/Hackintosh_OpenCore_Z490_i9_10850K_RX5500XT) |                                                              | 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com)      |
| MSI Z490 GODLIKE                                  | [链接](https://github.com/cuihairu/MEG-Z490-GODLIKE-i910900K-RX6900XT-Hackintosh) |                                                              | i9-10900k + RX6900XT <br />网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z590i Unify                                   | [链接](https://github.com/malibio/msi-z590i-unify-opencore)  |                                                              |                                                              |
| MSI PRO H610M-E                                   | [链接](https://github.com/cuihairu/MSI-PRO-H610M-E-i3-12100F-RX580-Hackintosh) |                                                              | Intel i3-12100F RX580  网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| MSI MPG Z690 EDGE TI                              | [链接](https://github.com/igarashikenshin/Hackintosh-MSI-Z690-EDGE-TWD4_i7-12700K_RX6800XT) |                                                              |                                                              |
| MSI Z790i EDGE                                    | [链接](https://github.com/conversun/Hackintosh-MSI-Z790i-EDGE-13900K-6900XT-OpenCore) |                                                              |                                                              |
| MSI MPG Z890I EDGE WIFI                           | [链接](https://github.com/kreactnative/hackintosh-tahoe-265KF-z890i-edge-wifi) |                                                              |                                                              |
| MSI Z890 EDGE TI                                  | [链接](https://github.com/xmpace/MSI-Z890-EDGE-TI-ULTRA-7-265k-HACKINTOSH-OPENCORE-EFI) |                                                              |                                                              |
| MSI Z890-P Wifi 7                                 | [链接](https://github.com/sonojo/Hackintosh-MSI-PRO-Z890-P-WIFI) |                                                              |                                                              |
| MSI Z97 Gaming 5                                  | [链接](https://github.com/plcharriere/Hackintosh/blob/master/Z97G5/) |                                                              | i5-4690K                                                     |
| MSI H81M P33                                      | [链接](https://github.com/inokoe/MSI-H81M-P33-Hackintosh-EFI) |                                                              | E3 1246 V3                                                   |

### Mini 迷你系列

| **台式（部分）**             | 发布地址                                                     | 教程地址                                                 | 备注                                                         |
| ---------------------------- | ------------------------------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------ |
| Asus PN62                    | [链接](https://github.com/cuteribs/hackintosh/tree/master/ASUS_PN62) |                                                          |                                                              |
| **Beelink EQR5**             | [链接](https://github.com/daliansky/Beelink-EQR5-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](                |
| Beelink SEi8                 | [链接](https://github.com/daliansky/Beelink-SEI8-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| Beelink SER5                 | [链接](https://github.com/daliansky/Beelink-SER5-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| Intel NUC8 Bean Canyon | [链接](https://github.com/HaloRage/nuc8-hackintosh-efi) | | Iris Plus 655 / HDMI+DP 音频 |
| Lenovo ThinkCentre M720q Tiny | [链接](https://github.com/BIANZHONGYNAG/ThinkCentre-M720q-Tiny-Hackintosh) | | i9-9900T / UHD 630 / BCM4360 |
| Cloud Hin H170               | [链接](https://github.com/kdwycz/cloud-hin-h170-stx-hackintosh) [链接](https://github.com/matri/hipda-h170-opencore) |                                                          | 云轩 H170                                                    |
| FEVM FN60G & V2 & WE 水冷    | [链接](https://github.com/daliansky/FEVM-FN60G-Hackintosh)   |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Deskmini-310                 | [链接](https://github.com/yuqi/Deskmini-310-Hackintosh)      |                                                          | Deskmini-310                                                 |
| Panasonic CF-SV1（改小主机） | [链接](https://github.com/Audrey-cn/sv1-hackintosh) | | i5-1135G7 / Iris Xe 80EU / WhateverXe 0.8.5 / Tahoe 26.7.3 |
| **GEEKOM miniFun9**          | [链接](https://github.com/daliansky/Geekom-miniFun9-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| **GEEKOM miniFun11**         | [链接](https://github.com/daliansky/Geekom-miniFun11-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| GMKTEC NucBox2               | [链接](https://github.com/laggykiller/hackintosh-gmk-nucbox2) |                                                          | 网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com)      |
| Soarsea mini PC              | [链接](https://github.com/EngLearnsh/Soarsea-i9-8950HK-Hackintosh) |                                                          | S200H                                                        |
| **Soarsea S210H**            | [链接](https://github.com/daliansky/SoarSea-S210H-Hackintosh) | [链接](https://item.taobao.com/item.htm?id=693991506304) | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| **Soarsea P310S**            | [链接](https://github.com/daliansky/SoarSea-P310S-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| CM238 i7-8950H UHD630 ALC269 | [链接](https://github.com/kkzzhizhou/S200H_I7-8750H_Hackintosh) |                                                          | S200H_I7-8750H 小主机                                        |
| I7-8850H 迷你主机            | [链接](https://github.com/n0jack/i78850h-minipc-hackintosh)  |                                                          |                                                              |
| T8 Plus (Intel N100) 迷你主机 | [链接](https://github.com/udonsari0101/t8plus-n100-hackintosh) | | Intel N100 / Sonoma |
| DQ77KB                       | [链接](https://github.com/siwilizhao/DQ77KB-I7-3770S-Hackintosh) |                                                          |                                                              |
| morefine S500                | [链接](https://github.com/daliansky/morefine-S500-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| morefine S500+ (5900HX / 5825U) | [链接](https://github.com/xinzhangsw/MoreFine-S500Plus-5900HX-Hackintosh-OpenCore) [链接](https://github.com/AfterYuWei/Morefine-S500-Hackintosh) | | Ryzen 9 5900HX / Sequoia；Ryzen 7 5825U / Tahoe |
| **morefine M600s**           | [链接](https://github.com/daliansky/morefine-M600s-Hackintosh) | [链接](https://item.taobao.com/item.htm?id=659725057885) | 小兵长期维护机型<br />网卡推荐：[BCM94360Z3](https://hackintosher.taobao.com) |
| TinyMonster ECO              | [链接](https://github.com/daliansky/TinyMonsterECO-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| TinyMonster PRO              | [链接](https://github.com/daliansky/TinyMonsterPro-Hackintosh) |                                                          | 小兵长期维护机型<br />网卡推荐：[BCM94360Z4](https://hackintosher.taobao.com) |
| Chuwi AuBox (8745HS) | [链接](https://github.com/DevMau5x/Chuwi-Aubox-8745HS-Hackintosh-Tahoe) | | Ryzen 7 8745HS / Radeon 780M / nullarc / 4K@60 / Tahoe 26.7.x |
| Beelink SER5 5600H | [链接](https://github.com/stellar-gemini/ser5-5600h-hackintosh-tahoe) [链接](https://github.com/passenger-9dev/beelink-ser5max-680m-hackintosh) | | Ryzen 5 5600H / AX210 修复 / Tahoe |
| ASRock DeskMini A300 | [链接](https://github.com/Yasin27878/Hackintosh-Asrock-A300) | | Ryzen 5 PRO 4650G / Vega 7 (NootedRed 0.9.0) / Sequoia 15.8.3 / OC 1.0.9 / MacPro7,1 |
| CWWK P6 (Intel N150) | [链接](https://github.com/wl-danshari/n150-hackintosh) | | Intel N150 Twin Lake / WhateverXe / Tahoe / 含待机功耗实测 |
| GEEKOM A8 | [链接](https://github.com/nxocin/GEEKOM-A8-Hackintosh-EFI) | | R7 8745HS / 780M / 16GB DDR5 / MT7922 / RTL8125BG / Tahoe 26.7.5 / nullarc + AuBox alpha / Experimental |

### NVIDIA 机型（台式机）

| 机型 | 链接 | 显卡 | 备注 |
| --- | --- | --- | --- |
| B550M + 5600X | [BirdRa1n](https://github.com/BirdRa1n/hackintosh-b550m-5600x-rtx5070) | RTX 5070 | macOS Tahoe, 锐利 HiDPI |
| H610M + 14400F | [NZJ-Jimmy](https://github.com/NZJ-Jimmy/Hackintosh-MSI-H610M-S-WIFI-RTX5060) | RTX 5060 | macOS Sequoia, OpenCore |
| 14600KF | [playGitboy](https://github.com/playGitboy/hackintosh-14600kf-rtx3060) | RTX 3060 | HiDPI / ALC897 / RTL8852BE |
| B550 + 5600G | [artpetrow](https://github.com/artpetrow-cmyk/opencore-b550-5600g-rtx2070) | RTX 2070 | macOS Tahoe |
| B760M + 12400F | [nanosan0](https://github.com/nanosan0/B760m-i5-12400f-AX201-RTX4060-Hackintosh-oc-efi) | RTX 4060 | OpenCore 1.0.8 |
| i7-6700K | [tarekwasfy01](https://github.com/tarekwasfy01/Hackintosh-i7-6700k-RTX-2080-Super-Opencore-EFI) | RTX 2080 Super | OpenCore |
| RTX 5060 Ti | [icliberen](https://github.com/icliberen/hackintosh-rtx_5060_ti-tahoe) | RTX 5060 Ti 16GB | Ryzen / Metal compute / 1440p 180Hz |
| Arrow Lake 245K | [ydd1126](https://github.com/ydd1126/skybreak) | RTX 3070 | macOS Tahoe |
| RTX 4090 | [gabrielmaialva33](https://github.com/gabrielmaialva33/Hackintosh-13900k-z790-ASUS-MAXIMUS-HERO) | RTX 4090 | i9-13900K / Z790 |
| RTX A5000 | [datanonymus](https://github.com/datanonymus/Dell-Precision-7760-Hackintosh) | RTX A5000 | Dell Precision 7760 / i7-11850H |
| ROG G16 + QEMU | [KangweiZhu](https://github.com/KangweiZhu/ROG-G16-2024-Hackintosh-QEMU-KVM) | RTX 4060 | QEMU/KVM + Metal / NullMoth |
| Ryzen + RTX 通用 EFI | [SameerAlSahab](https://github.com/SameerAlSahab/Hackintosh-Nvidia-RTX) | RTX 系列 | AMD Ryzen + RTX 组合 |
| Dell G15 风扇控制 | [1352714198aaaaa-cmd](https://github.com/1352714198aaaaa-cmd/dell-g15-black-apple-fan-control) | — | AWCC ACPI WMI 温控工具 |

### 台式机其它机型

| 机型名称                         | 发布地址                                                     | 教程地址                                                     | 备注             |
| -------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ---------------- |
| ACER Veriton D430                | [链接](https://github.com/SummerEmber/ACER-Veriton-D430)     |                                                              |                  |
| Acer Aspire TC-780 | [链接](https://github.com/Lost-Entrepreneur439/aspire-tc-780-hackintosh) | | Ventura / OC |
| Sony PS5 (Zen 2 SoC) | [链接](https://github.com/Forte500/PS5-Hackintosh) | | OpenCore + 原生 kext（Metal/WiFi/BT/Ethernet） |
| HP Pavilion 24-r031a AIO | [链接](https://github.com/StephenFromAccounting/HP-Pavilion-24-r031a-Hackintosh) | | i3-7100T / HD 630 / RTL8822BE / 触屏 TouchRelay / Sequoia 15.7.9 / iMac19,1 |
| 七彩虹 CVN B450M GAMING + 3500X + RTX 2080 Ti | [链接](https://github.com/sjqwert/cvn-b450m-hackintosh) | | NullMoth + SimpleHDA / Tahoe 26.7.2 |
| QNCT 台式机 | [链接](https://github.com/shubolab/qnct-tahoe-hackintosh) | | macOS 26 Tahoe EFI |
| HP OMEN 40L (Ryzen 7 7700 + RTX 4060 Ti) | [链接](https://github.com/OrcaWaveX/AMD-AM5-RTX40-Hackintosh) | | AMD AM5 + NullMoth RTX 40 系 / Tahoe 实验 |
| MSI MAG Infinite S3 14th | [链接](https://github.com/at3mic/hackintosh-mag) | | Tahoe / AirDrop 走 ForbiddenItlwm |
| Gigabyte X570 AORUS ELITE + 5950X + RX 6600 XT | [链接](https://github.com/Mathieumk2/Hackintosh-X570-Aorus-Elite-5950X-RX6600XT) | | Tahoe 26 / OC |
| ASUS PRIME B550M-K + R7 5700X3D + RX 6750 GRE | [链接](https://github.com/wanfy1/b550-tahoe-opencore) | | RX 6750 GRE 10G / Tahoe 26 |
| Lenovo P330 | [链接](https://github.com/diepnt90/hackintosh_p330) | | i7-8700 / 需 SecureBootModel=Disabled / Big Sur |
| MSI B760 / i5-12400F + RX 6600 XT | [链接](https://github.com/soul-cat/InterBlackMac) | | i5-12400F / MSI B760 DDR4 / RX 6600 XT 8GB / RTL8125 / Broadcom Wi-Fi / ALC897 / SimpleBCM + SimpleHDA / Sequoia 15 + Tahoe 26 双 EFI / MacPro7,1 |
| Lenovo S510 | [链接](https://github.com/fredricprem/Lenovo-S510-Hackintosh) | | i5-6400 / HD 530 / Monterey |
| Asus X99-Deluxe | [链接](https://github.com/Unleqxt/Asus-X99-Deluxe-EFI-OpenCore-Hackintosh) | | OpenCore EFI |
| MSI H110M PRO-VD + i5-7400 | [链接](https://github.com/Schoji/MSI-H110M-PRO-VD-i5-7400-Hackintosh-OpenCore-EFI) | | HD 630 / Sequoia / 睡眠唤醒 |
| i5-9400F + 技嘉 B365 HD3 + GTX 1660 Ti | [链接](https://github.com/wangmingfa/hackintosh-1401) | | MacPro7,1 伪装 / NullMoth + AX210 / 15.8.3 / 多机维护手册 |
| Alienware x14 R1 | [链接](https://github.com/hjn0618/hackintosh-alienware-x14r1) | | Tahoe 26.7.3 |
| GPD P2 Max 2019 | [链接](https://github.com/rowell1/GPD-P2-Max-2019-Hackintosh) | | OC 1.0.8 / Tahoe 26.7.3 / Wi-Fi 5 |
| 华南金牌 B75                     | [链接](https://github.com/ic005k/HUANAN-B75) [链接](https://github.com/LeUKi/Hackintosh-EFI-huanan_B75) |                                                              | e3-1230-v2 RX460 |
| Huanan X79 E5-2670, GTX650       | [链接](https://github.com/cheneyveron/clover-x79-e5-2670-gtx650) | [链接](https://github.com/cheneyveron/clover-x79-e5-2670-gtx650/blob/master/README.md) | 华南 x79 V2      |
| Huananzhi x99 f8                 | [链接](https://github.com/oscaroum/huananzhi_x99_f8)         |                                                              |                  |
| 华南X99TF | [链接](https://github.com/KGDJudy/HUANNA-X99TF-OC-9.1-EFI) | | |
| 华南B85-ITX 黑苹果                 | [链接](https://github.com/Mustang-Sun/HUANANZHI-B85-ITX-Hackintosh) |                                                              | i5-4690+16G、无独显、未安装wifi，声卡正常  |
| Ant Country X79 Basic            | [链接](https://github.com/m1qnet/X79-Hackintosh-Catalina)    |                                                              |                  |
| 华南 X79 + E5-2670 v2 (Ivy Bridge-EP) | [链接](https://github.com/Drovosek01/hackintosh-x79-ivy-bridge-opencore) | [链接](https://github.com/Drovosek01/hackintosh-x79-ivy-bridge-opencore/blob/master/english-version.md) | Xeon E5-2670 v2 + RX 580 / Monterey 12.6.1 |
| Supermicro x8dai                 |                                                              |                                                              | Xeon x5680       |
| X79 E5-2696-v2                   | [链接](https://github.com/cmd2001/X79-E5-2696-v2-R9-Nano-Clover-EFI) |                                                              | R9 Nano          |
| X79 X99                          | [链接](https://github.com/nguyenphucdev/OpenCore_X79_X99_Xeon_E5_2650v2) |                                                              |                  |
| X99                              | [链接](https://github.com/Cclown98/X99-OPENCORE-EFI-CATALINA-BIGSUR) [链接](https://github.com/Drovosek01/hackintosh-x99) |                                                              | Xeon E5-2666 v3 (Haswell-EP) / RX580 Nitro+ 4G 或 RX 6600 / OC + Clover |
| X99 K9 v2 Machinist | [链接](https://github.com/Andrej-Antipov/X99-K9-Machinist-Hackintosh) | | |
| PANSHI X99D4                     | [链接](https://github.com/Andywyh/PANSHI-X99-D4-OC-EFI)      |                                                              |                  |
| 七彩虹 Battle_Axe_C.B250M-HD     | [链接](https://github.com/liuoneping/Battle_Axe_C.B250M-HD-I5-7400-HD630-EFI) |                                                              |                  |
| 七彩虹 战斧C.B360M-HD 魔音版 V20 | [链接](https://github.com/swjtuhyq/colorful-b360m-efi)       |                                                              |                  |
| 七彩虹 CVN B460i                 | [链接](https://github.com/AlphaGHX/Hackintosh-CVN-b460i-efi) [链接](https://github.com/Coceki/CVN-B460i-EFI-Opencore) [链接](https://github.com/Bemly/hackintosh-b460i-mac26) |                                                              | 链接 3：i5-10400 + RX 6800 / AX200 / Tahoe 26.6.2 / OC 1.0.7 |
| 七彩虹 C.H110M-K D3 PRO | [链接](https://github.com/wecy-chen/C.H110M-K_D3_PRO) | | |
| Colorful CVN B760I FROZEN | [链接](https://github.com/Heming-Zhong/Colorful_CVN_B760I_FROZEN_WIFI_V20_hackintosh) | | |
| ONDA B460 SD4 | [链接](https://github.com/it1580/Hackintosh-ONDA-B460SD4-EFI) | | |
| ONDA H410 SD4                    | [链接](https://github.com/yinxianwei/ONDA-H410SD4-Hackintosh) |                                                              |                  |
| Onda P75U                        | [链接](https://github.com/hunanhjx/E3-1230v2_GTX760_OpenCore) |                                                              | E3-1230 v2       |
| Asrock Z390M ITX AC	|[1链接](https://github.com/Good0007/Asrock-Z390M-ITX-AC-Hackintosh-OC)	|		|		|
| Asus ROG STRIX B460-G GAMING	|[链接](https://github.com/JhonsonT/ROG-B460G-10400-UHD630-OPENCORE-BIGSUR)	|		|		|
| Gigabyte B460M Aorus Pro	|[链接](https://github.com/hendraanggrian/OpenCore-Gigabyte-B460M-Aorus-Pro)	|		|		|
| Gigabyte Z390 Aorus Pro	|[链接](https://github.com/blacklizard/gigabyte-z390-aorus-pro-wifi-hackintosh-opencore)	|		|		|
| ASRock B460 PG4	|[链接](https://github.com/Forne/oc-ASRock-B460-PG4)	|		|		|
| Gigabyte Z390M	|[链接](https://github.com/revunix/GIGABYTE-Z390M)	|		|		|
| MSI Pro VDH Max	|[链接](https://github.com/sileshn/Ryzentosh)	|		|		|
| Asus Strix X570-I	|[链接](https://github.com/aluveitie/RyzenMacPro)	|		|		|
| Gigabytes Z390i Pro Wifi	|[链接](https://github.com/k0Iry/opencore_z390i-pro-wifi_i7-9700k_rx580)	|		|		|
| MSI MAG B460M MORTAR|[链接](https://github.com/maemual/MSI-B460M-10700-5500XT)	|		|		|
| Gigabyte Z170X-Gaming	|[链接](https://github.com/barijaona/OpenCore_GA-Z170X-Gaming5)	|		|		|
| Asus Prime Z390A	|[链接](https://github.com/m4ary/OpenCore-Big-Sur-Asus-Prime-Z390A_i7-9700K_RX580)	|		|		|
| Gigabyte Z390 GAMING X	|[链接](https://github.com/extric99/Hackintosh-Gigabyte-Z390-GAMING-X-i9-9900k-5700XT)	|		|		|
| Asus PRIME B460I-PLUS 	|[链接](https://github.com/vulgo/prime-b460i-plus-hackintosh)	|		|		|
| MSI Prestige 15 A10SC		|[链接](https://github.com/wgjas2/MSI-Prestige-15-Hackintosh)	|		|		|
| Gigabyte B360M D3H	|[链接](https://github.com/samuelcarreira/Hackintosh-Big-Sur-Gigabyte-B360M-D3H-i3-8100-RX580-BCM943602CS-4K-monitor-OpenCore)	|		|		|
| MSI-B250M PRO-VDH-i5-7500	|[链接](https://gitee.com/akwangl/msi-b250-m-pro-vdh-i5-7500)	|		|		|
| 铭瑄B760M 终结者 D4	|[链接](https://github.com/nsinm/13400F-B760M-EFI) 	[链接](https://github.com/xiecang/Hackintosh-B760M-12490F-6600xt)	|	| 网卡推荐：[BCM94360CD](https://hackintosher.taobao.com) |
| 铭瑄 MS-B760ITX	|[链接](https://github.com/rbongIO/rbongIO-MaxSun-B760ITX-EFI) [链接](https://github.com/wyfhbb/MAXSUN-B760ITX-D4-Hackintosh)	|	|  |
| MAXSUN Terminator B760M Gaming | [链接](https://github.com/SummerEmber/MAXSUN-Terminator-B760M-Gaming) | | Hackintosh OpenCore EFI |
| 铭瑄z790m	|[链接](https://github.com/xxy6910/13700k_z790m_EFI)	|	|	|
| MAXSUN Terminator-Z790M-D5	|[链接](https://github.com/sonojo/Terminator-Z790M-D5)	|	|	|
| 精粤B760i Snow Dream	|[链接](https://github.com/zhongjiachao/JingyueB760i-hackintosh-Opentcore-EFI)	|	|	|
| 精粤 B760M GAMING WIFI V1.0 | [链接](https://github.com/superman2003/b760m-12600kf-rtx5060-tahoe) | | i5-12600KF / RTX 5060 / AX201 / Tahoe 26.7.4 |
| i7-9700KF + ASUS B360-G Gaming | [链接](https://github.com/elieserme/hackintosh) | | RX 6600XT / 32GB / OC 1.0.8 / Tahoe 26.7.3 / SMBIOS MacPro7,1 |
| X99-D3（Xeon E5-2673 v3 + Radeon Pro VII） | [链接](https://github.com/shilongzhou/X99-D3_EFI) | | Sequoia 15.4.1 / OC REL-108（RapidEFI 方案）/ BCM94360 / ALC897 |
| Gigabyte H81M-S2PV | [链接](https://github.com/blu5krins/hackintosh-tahoe-h81m-s2pv) | | Tahoe 26.3 / OC 1.0.5 / Win10 双系统 / FileVault preboot 修复 |
| ASUS ROG Ally RC71L（掌机） | [链接](https://github.com/0xAnch0r/ROG-ALLY-HACKINTOSH) | | Ryzen Z1 Extreme / Radeon 780M / 16GB / Tahoe 26.7.5 / OC 1.0.8（实验机，Metal 3） |
| 尔英 G660I ITX i9-12900HK | [链接](https://github.com/ispace-top/Hackintosh-EFI-Erying-12900hk-ITX-AX210-RX5500XT) | | i9-12900HK / RX 5500XT / AX210 / Sequoia 15.6.1 / OC 1.0.5 |

## 硬件兼容列表

### Intel 11-14 代核显 & AMD Radeon 驱动支持

Hackintosh 下 Intel 第 11-14 代（及之后）核显和 AMD RDNA3 iGPU 的驱动方案汇总。

#### Intel Iris Xe / UHD 770（11th-14th Gen）

| 驱动 | 链接 | 支持芯片 | 备注 |
| --- | --- | --- | --- |
| WhateverGreen | [acidanthera](https://github.com/acidanthera/WhateverGreen) | 旧款 UHD 620/630 | 最稳定方案 |
| WhateverXe | [b00t0x](https://github.com/b00t0x/WhateverXe) ★370 | Iris Xe (Tiger Lake+) / UHD 770 | Metal 加速主力 |
| WhateverXe Graphics 安装包 | [b00t0x](https://github.com/b00t0x/WhateverXe-Graphics) | Iris Xe (Tiger Lake+) / UHD 770 | 官方签名 .pkg 安装器（重建 AuxKC，不改 System 与快照），需 Lilu ≥ 1.7.2 + AMFIAnchor |
| WhateverXe Patched | [belugaa-01](https://github.com/belugaa-01/WhateverXe-Patched) | 12th/13th Gen 扩展 | 12th/13th Gen 扩展支持 |
| WhateverXe Next | [Minorli](https://github.com/Minorli/WhateverXe-Next) | 全 Intel Xe 系列 | 独立开发分支 |
| WhateverXe Graphics 24H232 | [WangHaoZhengMing](https://github.com/WangHaoZhengMing/WhateverXe-Graphics-24H232-Port) | Tahoe 24H232 | eDP handoff + 亮度修复 |
| Iris Xe Driver Research | [wallali77666](https://github.com/wallali77666-cyber/iris-xe-macos-driver) | Tiger Lake Gen12 | IXFB/IXRM/Metal-on-Vulkan |
| IrisXeMetal | [zep245](https://github.com/zep245/IrisXeMetal-Driver-macOS) | Tiger Lake Iris Xe (8086:9A49) | 开源 Metal 驱动，Tahoe |
| Gemini Lake 显卡加速 | [3CatSpam](https://github.com/3CatSpam/macOS-Mojave-Gemini-Lake-Kext) | Gemini Lake (UHD 600/605) | Lilu 插件，Metal/OpenGL（Mojave） |
| XeGuC | [rodgod-rr](https://github.com/rodgod-rr/XeGuC) | Intel Xe (GuC 固件) | Lilu 插件：加载 GuC 70 + SLPC 调频 |
| WhateverGreen-IceLake-HDMIB | [miyatimusica](https://github.com/miyatimusica/WhateverGreen-IceLake-HDMIB) | Ice Lake LP (DDI B) | 开启 Ice Lake HDMI 输出 |
| WTLLegionCpuPower | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionCpuPower) | Arrow Lake (Core Ultra 200HX) | Lilu 插件：真实频率 / 功耗，解除 30W 限制 |
| WTLLegionCbmrFix | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionCbmrFix) | Legion 5 15IAX10 等 | OpenCore UEFI 驱动，修复 vm_page_validate_no_references 内核 panic |
| WTLLegionOpenCore | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionOpenCore) | Legion 5 15IAX10 (Core Ultra 9 275HX) | OpenCore 1.0.8 EFI + ACPI / Tahoe 26.7.2 + Sequoia |

**参考机型：**

| 机型 | 链接 | GPU | 备注 |
| --- | --- | --- | --- |
| Dell Inspiron 5510 | [ViniciusCostaGrillo](https://github.com/ViniciusCostaGrillo/Hackintosh-Inspiron-5510-IrisXe-Tahoe) | Iris Xe 8086:9A49 | Metal 2 / Tahoe |
| ThinkPad P1 Gen 5 | [khucxtriendev](https://github.com/khucxtriendev/irisxegraphic-i712800h-efi) | i7-12800H | Iris Xe / macOS |
| Alder Lake i5-1235U | [Aniket601](https://github.com/Aniket601/AlderLake-IrisXe-OpenCore) | Iris Xe 8086:46A0 | Metal 2 / OpenCore |
| MSI Tiger Lake i7-1195G7 | [dwiwinarno911](https://github.com/dwiwinarno911/opencore-msi-tigerlake-irisxe) | Iris Xe 8086:9A49 | Xe-LP Metal / Sequoia |
| Dell XPS 13 Plus 9320 | [JulioNectar](https://github.com/JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe) | Raptor Lake Iris Xe | Metal / Tahoe |
| Dell XPS 9720 | [jkbuha](https://github.com/jkbuha/XPS-9720-AlderLake-OpenCore) | i9-12900HK / Iris Xe | Tahoe / OpenCore |
| Lenovo ThinkBook 14+ 2022 | [yangchengwu-1](https://github.com/yangchengwu-1/thinkbook-14p-2022-hackintosh) | i5-12500H | macOS 26 + WhateverXe |
| Lenovo 小新 Air14 IRP8 | [Wtrwx](https://github.com/Wtrwx/Lenovo-Air14-IRP8-Hackintosh) | 实验性 | WhateverXe 源码 |
| ASUS VivoBook X421EA | [khoanguyen1808](https://github.com/khoanguyen1808/ASUS-VivoBook-X421EA-Hackintosh) | Iris Xe 1536MB | Sequoia / QE/CI |
| Samsung Galaxy Book3 Ultra | [vikenzo196](https://github.com/vikenzo196/GalaxyBook3Ultra-Hackintosh) | Iris Xe | Tahoe / 2880x1800 OLED 120Hz |
| X-STATION V2 | [Akariayumu](https://github.com/Akariayumu/xstation-v2-hackintosh) | i7-1165G7 / Iris Xe | Sequoia / 版本变更记录 |
| Monster Abra A5 V19.2 | [emir34-34](https://github.com/emir34-34/monster-abra-a5-hackintosh) | i5-12500H / Iris Xe | Tahoe |
| dynabook G83/HS | [xiananliu](https://github.com/xiananliu/g83-11gen-hackintosh-tahoe-efi) [yspcn](https://github.com/yspcn/dynabook-g83-hs-1c-shp14b8-hackintosh-efi) | i5-1135G7 | 单 C 口 / 板载 4G 内存 / SHP14B8 屏，Sequoia 15.8.3 | Tahoe / Sequoia / OC 1.0.8 |
| ASUS VivoBook X415JA | [miyatimusica](https://github.com/miyatimusica/EFI-ASUS-X415JA-i5-1035G1) | i5-1035G1 (Ice Lake) | Sequoia |
| ASUS ROG Strix SCAR 18 G835LXG | [saeckl](https://github.com/saeckl/ROG-Strix-SCAR18-G835LXG-macOS) | UHD / Iris Xe | Tahoe / TAS2781 喇叭驱动 |
| ASUS TUF F16 FX607JVB | [mahmu78](https://github.com/mahmu78/ASUS-TUF-Gaming-F16-FX607JVB-Hackintosh) | Core 5 210H | Sequoia / WIP |
| ThinkBook 14+ 2024 | [samwu07](https://github.com/samwu07/xegfx-thinkbook14plus-mtl) | Meteor Lake 7D55 | XeGfx 桌面合成 |
| ASUS Vivobook X513EP | [Soumyo78](https://github.com/Soumyo78/macOS-Tahoe-Asus-Vivobook-X513EP) | i7-1165G7 / Iris Xe | Tahoe / OpenCore |
| Dell XPS 13 Plus 9320 (Raptor) | [jkbuha](https://github.com/jkbuha/XPS-9320-RaptorLake-OpenCore) | i7-1360P / Iris Xe | Tahoe / WhateverXe |
| Dell XPS 17 9720 | [jkbuha](https://github.com/jkbuha/XPS-9720-AlderLake-OpenCore) | i9-12900HK / Iris Xe | Tahoe / eGPU |
| Dell OptiPlex Micro 12700T | [palermostest25](https://github.com/palermostest25/dell-optiplex-micro-12700t-hackintosh) | i7-12700T / UHD 770 | Tahoe / WhateverXe |
| Lenovo ThinkPad T15 Gen2 | [manojbarot1](https://github.com/manojbarot1/lenovo-T15-Gen2-hackintosh) | Tiger Lake / Iris Xe | Ventura / WhateverXe |
| Dynabook G83 | [Kansamu216](https://github.com/Kansamu216/dynabook-g83-macos-tahoe) [ershixiongdi-spec](https://github.com/ershixiongdi-spec/G83-Hackintosh) | PORTEGE X30L-J / Iris Xe | 双系统 / 单系统工具集 v1.4.0 | Tahoe / WhateverXe |
| HP EliteBook 830 G8 | [abdulrahman-software](https://github.com/abdulrahman-software/HP-Elitebook-G8-830-11th-gen-EFI) | 11th Gen / Iris Xe | Big Sur / WhateverXe |
| Alder Lake-H MoDT | [yuanyiHY](https://github.com/yuanyiHY/opencore-alder-lake-h-modt) | i7-13500H / Iris Xe | Tahoe / OpenCore |
| ThinkBook 14 G5+ IRH | [mengguizzz](https://github.com/mengguizzz/ThinkBook14-G5-IRH-Hackintosh-Tahoe) | i5-13500H / Iris Xe | Tahoe / WhateverXe |

#### Intel Core Ultra 核显（Meteor Lake / Arrow Lake）

Intel 第 14 代（Meteor Lake）及第 200 系列（Arrow Lake）Core Ultra 处理器核显（Xe-LPG / Xe2）的驱动方案：

| 驱动 | 链接 | 支持芯片 | 备注 |
| --- | --- | --- | --- |
| WTLIntelGfx | [watchthelight-labs](https://github.com/watchthelight-labs/WTLIntelGfx) ★66 | Meteor Lake / Arrow Lake / Core Ultra | Metal + Vulkan，基于 Linux i915 移植 |
| XEGFX-MIGRATE | [change-48](https://github.com/change-48/XEGFX-MIGRATE) | Xe-LPG (Arrow Lake) | macOS 26 桌面合成 / Vulkan |
| ArrowWhatever | [Mountainatic](https://github.com/Mountainatic/ArrowWhatever) | Core Ultra 9 275HX | 实验性，XeGfx + XeMTL + Mesa ANV |
| ArcMTL | [longurara](https://github.com/longurara/ArcMTL) | Intel Arc / Meteor Lake / Xe-LPG | Metal 3 + Vulkan 1.3 |
| Meteor Lake Xe-LPG | [VedCloud](https://github.com/VedCloud/Meteor-Lake-Xe-LPG-Metal-Graphics) | Meteor Lake Xe-LPG | Metal / Vulkan 翻译层 |
| CoreUltraGraphics | [VedCloud2](https://github.com/VedCloud2/CoreUltraGraphics) | Core Ultra (Xe-LPG) | IOKit kext 基础驱动 |
| Latitude 5450 MTL | [zeyadhost](https://github.com/zeyadhost/latitude-5450-meteor-lake-macos) | Meteor Lake | macOS Metal 驱动 |

**参考机型：**

| 机型 | 链接 | CPU | GPU | 备注 |
| --- | --- | --- | --- | --- |
| ThinkBook 14+ 2024 | [samwu07](https://github.com/samwu07/xegfx-thinkbook14plus-mtl) | Meteor Lake 7D55 | Xe-LPG | XeGfx 桌面合成 |
| Arrow Lake 245K | [ydd1126](https://github.com/ydd1126/skybreak) | Core Ultra 245K | Xe2 + RTX 3070 | macOS Tahoe |
| Z890 AERO G + 285K | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z890-AERO-G-CORE-ULTRA-9-285K-2x-RX6600-DUAL-GPU-PUBLIC) | Core Ultra 9 285K | Xe2 + 双 RX 6600 | 双 GPU |

#### Intel Arc 独立显卡（Xe2 / Battlemage）

Intel Arc 独立显卡（DG2/Battlemage）在 macOS 下的 Metal 驱动方案。该驱动基于 nullmoth 的 Metal 插件栈改造，复用 Mesa ANV（Vulkan）作为底层。

| 项目 | 链接 | 支持显卡 | 备注 |
| --- | --- | --- | --- |
| intel-gpu-macos-driver | [yusufklncc](https://github.com/yusufklncc/intel-gpu-macos-driver) ★11 | **Arc B580**（8086:E20B）实测 / **B570**（E20C）0.1.4 起<br />Pro B60（E211）/ Pro B50（E212）下一版本<br />Pro B70（E223）需 boot-arg `-intelxe_allow_g31` | Linux `xe` 风格内核驱动 + Mesa ANV + Metal-on-Vulkan + VideoToolbox |
| ArcXe | [ctytech](https://github.com/ctytech/arcxe) | Arc A 系列 DG2（A750/A770/A580/A380/A310 + 移动版） | 实验：A750 实机/虚拟机验证，需放宽 SIP + 关 AMFI 代码签名 |

**技术栈：**

```
Metal / WindowServer / OpenGL / OpenCL
        │  NVMTLDriver.bundle（nullmoth Metal 插件，AIR→SPIR-V）
        │  Mesa ANV (libvulkan_intel.dylib) — Vulkan + Vulkan Video
        │  NMXAccel.kext / NMXAGDC.kext（IOAccelerator / 显示管道）
        │  IntelXeFB.kext（IOFramebuffer：模式 / EDID / VRR / 翻页）
        ▼  IntelXe.kext（GuC/HuC、GGTT/PPGTT、VRAM、引擎、xe uAPI）
   Intel Arc GPU（BMG-G21）
```

**支持范围与实测数据：**

| 项目 | 状态 |
| --- | --- |
| macOS | 26 Tahoe（26.7.1 实测）· 15 Sequoia（同源构建，未复测）· 仅 x86_64 |
| 硬件要求 | OpenCore + Above 4G Decoding + Resizable BAR；单台 DisplayPort 显示器 |
| 实测平台 | Z790 + i7-14700K |
| 桌面 | GPU 合成、165fps 窗口拖动 / 180Hz、VRR、HiDPI、硬件光标、睡眠唤醒 |
| Geekbench 7 | Metal **95.7k** · OpenCL **85.5k**（约为 Windows Vulkan/OpenCL 的 86% / 79%） |
| Metal 3 | 应用 / Chrome / 游戏；含光线追踪（`intel-rt`）；着色器磁盘缓存 |
| OpenGL / OpenCL | 经 Apple GL-over-Metal、OpenCL-over-Metal；可选 Zink 原生 GL |
| Vulkan | Mesa ANV，可选 `-vulkan.zip` 供 Wine DXVK / vkd3d-proton 使用 |
| 视频 | H.264 / HEVC / AV1 / VP9 解码（4K 位精确且快于 Windows）；H.264 / HEVC / AV1 编码 |
| 混合 CPU | 12-14 代 / Arrow Lake 可选 `HybridPM.kext`（Lilu 插件）恢复 P 核满频 |

**安装要点：**

1. 先用普通 OpenCore EFI 装好 macOS（安装器走显卡固件输出，无需核显）
2. `config.plist` 调整：放宽 SIP、AMFI boot-arg、两个 quirk、`ReconnectGraphicsOnConnect = false`
3. 安装 **IntelXe Manager** 应用（下载对应版本并安装 / 校验签名 / 可回滚）
4. EFI 内加入 `IntelXe.kext` 与显卡 ACPI 路径表，重启后显示器接显卡

> ⚠️ **实验性**：需放宽系统安全（SIP/AMFI、未签名 kext），构建失败可能导致无法开机。请先准备可启动的 OpenCore U 盘，安装前可用 `./install.sh --undo` 回退。目前仅 B580 经实机验证，仅支持单 DisplayPort 显示器。

**已知限制：**

- macOS 无法映射大于 1GB 的 BAR，12GB 显存中仅 1GB 对 CPU 可见
- 第二台显示器暂不支持
- 未拷贝到系统卷时，Safari 走软件渲染路径（部分 CSS 滤镜元素不显示）
- 安装后首次登录需重新编译着色器，前几秒略卡
- GuC 低延迟提示默认关闭（开启后偶发 `MEMORY_CAT_ERROR`）
- 首会话即为 VideoToolbox 编码的命令行工具（ffmpeg）看不到编码器

**相关项目：**

| 项目 | 链接 | 备注 |
| --- | --- | --- |
| nullmoth | [nullmoth](https://github.com/nullmoth/nvidia-macos-driver) | Metal 插件 / AIR→SPIR-V 翻译器 / 加速 kext 来源 |
| metal2vulkan | [steelbrain](https://github.com/steelbrain/metal2vulkan) | 翻译器原型 |
| Mesa ANV | [mesa3d.org](https://mesa3d.org) | Vulkan 驱动 |
| ArcMTL | [longurara](https://github.com/longurara/ArcMTL) | 另一路 Arc / Xe-LPG 尝试 |

#### AMD Radeon（全系支持）

| 驱动 | 链接 | 支持芯片 | 备注 |
| --- | --- | --- | --- |
| NootRX | [ChefKissInc](https://github.com/ChefKissInc/NootRX) | RX 5000/6000/7000 (RDNA/RDNA2/RDNA3) | 独立显卡主力驱动 |
| NootedRed | [ChefKissInc](https://github.com/ChefKissInc/NootedRed) | 核显 iGPU | iGPU 支持 |
| RX 780M Hackintosh | [OscarrWu](https://github.com/OscarrWu/780m-hackintosh) | 780M (RDNA3) | 原生 kext，PSP/SMU/GPU 直接上电 |
| nullarc | [luuumi-dev](https://github.com/luuumi-dev/nullarc) | 780M | Metal / WindowServer 120Hz / Vulkan |
| RX 9070 RDNA4 | [RX4Darwin](https://github.com/RX4Darwin/AMDRadeonRDNA4) | RX 9060/9060 XT/9070/9070 GRE/AI PRO R9700 (RDNA4) | Lilu 插件，原生 Metal/OpenGL/Vulkan（可切 paravirtual GPU） |
| Navi3Darwin | [vv1raq](https://github.com/vv1raq/Navi3Darwin) | RX 7000 系 (RDNA3 Navi 31/32/33) | 实验性从零实现的 RDNA3 驱动 |
| RX 9070 / 9060 XT 驱动合集 | [ekremx25](https://github.com/ekremx25/9070XT-9060XT-Hackintosh-macOS) [ekremx25/macOS27](https://github.com/ekremx25/9070XT-Hackintosh-macOS27) | RX 9070 / 9070 XT / 9060 XT (RDNA4) | kernel 驱动 + 分发工具 |
| RX 9070 XT 装机记录 | [806118964](https://github.com/806118964/rx9070xt-macos-tahoe) | RX 9070 XT (Navi 48) | ZooTycoon 于 Ryzen 7 9850X3D 上的 Tahoe 26.7.3 实装 |
| PolarisPro | [exo273](https://github.com/exo273/PolarisPro) | Polaris gfx803 (RX 470/480/570/580) | Rust 实现的 Metal 3/4 驱动（开发中） |
| Radeon 890M (Strix Point) | [thanhnndev](https://github.com/thanhnndev/strix-890m-macos) | Radeon 890M (Strix Point) | 驱动栈 + 安装/验证文档 |
| RX 7900 XT | [leolivm](https://github.com/leolivm/vermilion) | RX 7900 XT (RDNA3) | 高刷新率 / 多显示器 |
| AMDGPU macOS | [lemonade-sdk](https://github.com/lemonade-sdk/mac_linuxgpu) | 全 AMD Radeon | Linux amdgpu 驱动移植 |
| RedNavi（RX 7800 XT） | [rednavi-devs](https://github.com/rednavi-devs/RedNavi) ★46 | RDNA3 Navi 32/33（RX 7800 XT / 7700 XT / 7600） | 原生显示 + Vulkan (RADV) + Metal，实验性 Beta（需 SIP 关闭）；原 Helemen7 仓库已迁移 |
| RX 9060 XT 驱动 | [pastasugo89](https://github.com/pastasugo89/RX9060XT_macOS_driver) | RX 9060 XT (Navi 44) | 实验性 Metal 驱动 |
| Tahiti VCE 编码 | [Fedex2002](https://github.com/Fedex2002/tahiti-vce-macos) | Tahiti 系列 (HD 7000/R9) | H.264 硬件编码 + OCLP |
| Radeon 680M RembrandtGfx | [wzh4869](https://github.com/wzh4869/Radeon-680M-Hackintosh) | 680M（Rembrandt，rev 02/c7）| 源码快照+兼容补丁+测试工具，Tahoe 26.7.2 / 25G332 / 内屏 120Hz |
| Radeonized（Rembrandt 上游） | [FranciumOS-org](https://github.com/FranciumOS-org/Radeonized) | 680M / 660M（Rembrandt，1002:1681）| 官方 kext + Lilu 插件 + Framebuffer 三件套，Sequoia / Tahoe，MIT |
| 660M Metal | [rthh21](https://github.com/rthh21/660m-Metal) | Radeon 660M（Rembrandt）| Lilu 插件，让 Navi 23 驱动栈跑在 660M 上，Tahoe 26.7 / OC 1.0.8 |
| ninpia（全栈） | [lhdswl](https://github.com/lhdswl/ninpia) | 780M / 760M / 740M（Phoenix / Hawk Point）| Clean-Room MIT 全栈驱动：内核调度 + ProMotion DRR + 视频，Tahoe 26.x |
| Strix Point Radeon | [Shrewdzl](https://github.com/Shrewdzl/strix-point-radeon-macos) | Radeon 880M / 890M（Strix Point
| hackbook-radeon | [aalmamunsikder](https://github.com/aalmamunsikder/hackbook-radeon) | RX 6000 系列 | 免费 macOS 显卡驱动 |，RDNA 3.5）| preview 阶段，AI 辅助生成，实验性 |

**参考机型：**

| 机型 | 链接 | CPU | GPU | 备注 |
| --- | --- | --- | --- | --- |
| GPD Win Max 2 | [caoshiyuan0211](https://github.com/caoshiyuan0211-blip/winmax2-2022-6800u-hackintosh) | Ryzen 7 6800U | 680M | Sequoia / Metal |
| NucBox M8 | [youngminz](https://github.com/youngminz/m8-hackintosh) | Ryzen 5 6650H | 660M | RembrandtGfx / Metal |
| ADVAN Workmate 1405 | [Budhycc](https://github.com/Budhycc/ADVAN-Workmate-1405) [OC 1.0.8 版](https://github.com/Budhycc/ADVAN-Workmate-1405-Ryzen5-3500U-OpenCore-HackinTosh) | Ryzen 5 3500U | Vega 8 | NootedRed 0.9.0 / Sequoia 15.8.3 / SMBIOS MacBookPro16,3 / 另附 OC 1.0.8 版（README 残留未解决冲突标记） |
| ADVAN Workplus 1701 | [madesukradi00](https://github.com/madesukradi00/AdvanWorkplus-Hackintosh) [GeZaM8](https://github.com/GeZaM8/hackintosh-advan-workplus) | Ryzen 5 6600H | Radeon 660M | 660m-Metal / MT7922 / Tahoe 26.7 |
| ThinkPad T495s | [vluncasu](https://github.com/vluncasu/ThinkPad-T495s-macOS) | Ryzen 7 3700U | Vega 10 | NootedRed |
| Ryzen 5700U | [luuconghoangnam](https://github.com/luuconghoangnam/hckintosh_AMD_MacOS13) | Ryzen 7 5700U | 核显 | NootedRed |
| MECHREVO 无界15XA | [QiRanChenk](https://github.com/QiRanChenk/MECHREVO-WUJIE15XA-8745HS-Hackintosh) | Ryzen 7 8745HS | 780M | macOS Tahoe |
| MECHREVO 无界14X Pro | [gg723](https://github.com/gg723/Wujie-14X-Pro-Hackintosh) | Ryzen 7 H255 | 780M | macOS Tahoe |
| MECHREVO 无界14XA (8745HS) | [jonnnnnny](https://github.com/jonnnnnny/WUJIE14XA-8745HS-Hackintosh-EFI) | 8745HS / 780M | Tahoe / 基于 15XA 8745HS 扩展 |
| 同方 7840HS | [kevin8717](https://github.com/kevin8717/TongFang-7840HS-Hackintosh) | Ryzen 7 7840HS | 780M | macOS 26 |
| 机械无界14 7840HS | [bbbbrt](https://github.com/bbbbrt/mechrevo-wujie14pro-7840hs-780m-hackintosh-efi) | Ryzen 7 7840HS | 780M | EFI |
| Firebat U6C | [luuumi-dev](https://github.com/luuumi-dev/firebat-u6c-hackintosh-efi) | Ryzen 7 H 255 | 780M | Sonoma |
| Corsair A1600 Voyager | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-CORSAIR-a1600-RYZEN-7-6800HS-dGPU-RX6800M-AX210NGW-20261105-PUBLIC) | Ryzen 7 6800HS | RX 6800M | Sequoia |
| B850M + 9600X | [icliberen](https://github.com/icliberen/hackintosh-opencore-sequoia-tahoe-msi_b850m_g-ryzen5_9600x-rx570-rx5500xt) | Ryzen 5 9600X | RX 570 / RX 5500 XT | Sequoia / Tahoe |
| B450 + 5600G | [n4zguu1](https://github.com/n4zguu1/Rayzen-dGPU-B450-hackintosh) | Ryzen 5 5600G | RX 580 | B450 独显 |
| B650M + 7950X | [akirakani-kei](https://github.com/akirakani-kei/7950X-6650XT-B650M-Hackintosh) | Ryzen 9 7950X | RX 6650 XT | B650M |
| B550M + 5700X | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-B550M-DS3H-RYZEN-7-5700X-RX-6600XT-20260508-PUBLIC) | Ryzen 7 5700X | RX 6600 XT | B550M / Tahoe |
| A320M + 5500X3D | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-ASUS-PRIME-A320M-A-AMD-RYZEN-5-5500X3D-RX-6600-WITHOUT-WIFI-20260617-PUBLIC) | Ryzen 5 5500X3D | RX 6600 | A320M / Tahoe |
| X870E + 7700 | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-MSI-X870E-GAMING-PLUS-WIFI-RYZEN-7-7700-RX-6600-20260310-PUBLIC) | Ryzen 7 7700 | RX 6600 | X870E / Tahoe |
| X399 + 2920X | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-X399-DESIGNARE-EX-THREADRIPPER-2920X-RX-5700-XT-BCM94360CD-AIRDROP-20261006-PUBLIC) | Threadripper 2920X | RX 5700 XT | X399 / AirDrop |
| m75q Gen3 | [BensonJia](https://github.com/BensonJia/Hackintosh_m75q_gen3_perfect) | Ryzen 7 5700G | Pro WX4100 | Lenovo 迷你主机 |
| MSI Bravo 15 B7ED | [vodangtue](https://github.com/vodangtue/Hackintosh-MSI-Bravo15-Radeon660M) | Ryzen 5 7535HS | **660M** | Tahoe 加速 / 音频 / Wi-Fi |
| WOOKING X15 | [atp-gh](https://github.com/atp-gh/EFI-WOOKING-X15-8745HS-780m-OpenCore-Hackintosh) | Ryzen 7 8745HS | 780M | OpenCore |
| MECHREVO 无界14XA | [oboyoqknuuy29414](https://github.com/oboyoqknuuy29414-bit/wujie14xa-hackintosh) | Ryzen 7 H 255 | 780M | 安装与排障文档 |
| MSI Bravo 15 C7VFKP | [miladtahanian](https://github.com/miladtahanian/MSI-Bravo-15-C7VFKP-macOS-Tahoe-EFI) | Ryzen 7 7735HS | 核显 | Tahoe EFI |
| Beelink SER 5800H | [fenghelao](https://github.com/fenghelao/Hackintosh-Beelink-SER-5800H-Tahoe) | Ryzen 7 5800H | Vega | NootedRed / AX200 |
| AMD Athlon PRO 300U | [lorzzn](https://github.com/lorzzn/300u-hackintosh-15) | Athlon PRO 300U | Vega | 迷你主机 / NootedRed |
| K8 迷你主机（Ryzen 7 H 255） | [izerok](https://github.com/izerok/k8-tahoe-hackintosh) | 780M | Zen4 xHCI 修复 | Tahoe |
| 天钡 GEM12 | [pcdgck](https://github.com/pcdgck/gem12-tahoe-hackintosh) | Ryzen 7 8845HS / 780M | nullarc 780M + AX210 | Tahoe |
| 天钡 G-FLIP | [BreakHash](https://github.com/BreakHash/g-flip-8945hs-hackintosh) | Ryzen 9 PRO 8945HS / 780M | 4K HiDPI / nullarc |
| MECHREVO 无界S 迷你 (F7BSC) | [sfyyy](https://github.com/sfyyy/mechrevo-f7bsc-hackintosh) | Ryzen 7 7840H | macOS 26 + 驱动补丁 |
| MECHREVO 无界14 2023 (R7-7735H) | [zhengyun21](https://github.com/zhengyun21/MECHREVO-WUJIE-14-2023-R7-7735H-Hackintosh-OpenCore) | Ryzen 7 7735H / 680M | AX210 / Sequoia |
| ThinkPad AMD | [ThinkDifferentInc](https://github.com/ThinkDifferentInc/ThinkPad-AMD) | Ryzen 全系 | 核显 | Tahoe 预烘焙 EFI |
| 联想小新 Air 14 ARE 2020 | [链接](https://github.com/SilenceCheung/Lenovo-XiaoXin-Air-14-ARE-2020-Hackintosh) | | Ryzen 5 PRO 4650U / RTL8822CE | Sequoia Metal 3 |
| ASUS ROG Zephyrus G14 2024 (GA403WM) | [链接](https://github.com/thanhnndev/ga403wm-hackintosh) | | Ryzen AI 9 HX 370 / MT7925 | AMD xHCI USB 修复 |
| Radeon 610M (Mendocino) | [RLuf](https://github.com/RLuf/hackintosh-radeon-610m-sequoia) | Radeon 610M (Mendocino) | Metal 3 加速 + GPU 合成显示 / Sequoia 15.8.1 |
| MECHREVO 星耀14 (Ryzen AI 9 H 365) | [链接](https://github.com/Shrewdzl/MECHREVO-XingYao14-H365-macOS26-EFI) | | Ryzen AI 9 H 365 / Radeon 880M | macOS 26 |
| Lenovo LOQ 15AHP10 | [链接](https://github.com/burugou05-wq/Lenovo-LOQ-15AHP10-Hackintosh) | | Ryzen 7 250 / RTX 5060 | Sequoia |
| Lenovo IdeaPad 330-15ARR | [链接](https://github.com/Mithun-S-0071/Lenovo-330-15ARR-Hackintosh-Tahoe) | Ryzen 5 2500U | Vega 8 | NootedRed / Tahoe Recovery |
| Lenovo 小新 Pro 14 2021 锐龙版 (82MS) | [链接](https://github.com/LACHENNG/EFI) | Ryzen 7 5800H | Vega 8 (Cezanne) | NootedRed fork v0.9.0-pre / OC 1.0.1 / CSM 配置多套可切 |
| COLORFIRE B650M + 9900X + RX 7800 XT | [链接](https://github.com/KawaiiHachimi/B650M-9900X-7800XT-hackintosh) | | Ryzen 9 9900X / RX 7800 XT (Navi 32) | Tahoe 26.7.x |
| RX 7700 XT (Navi 32) | [sahilvekariya27-arch](https://github.com/sahilvekariya27-arch/Hackintosh7700XT-Public) | — | RX 7700 XT | Metal 3 / Mesa RADV / Tahoe 26.7.3 |


### NVIDIA（NullMoth 驱动）

NVIDIA GPU 通过 NullMoth / nvidia-macos-driver 驱动在 Hackintosh 上实现 Metal 加速。以下为基于该驱动的机型/项目汇总：

#### NVIDIA 驱动 & 工具

| 项目 | 链接 | 备注 |
| --- | --- | --- |
| **nvidia-macos-driver** | [nullmoth](https://github.com/nullmoth/nvidia-macos-driver) ★4653 | **主驱动仓库**（原作者），Metal 驱动本体 |
| **Liberator** | [nullmoth](https://github.com/nullmoth/liberator) ★178 | **macOS 27 安装/升级工具**：将 OpenCore PC + NullMoth NVIDIA 驱动从 macOS 15/26 迁移到 macOS 27（Golden Gate），一键 Prepare / Cancel / Remove，Beta 阶段 |
| NullMoth 1401 | [nullmoth](https://github.com/nullmoth/1401) | 构建 PC 上第一个 macOS 安装的基础工具 |
| optC CI | [nvdorman](https://github.com/nvdorman/nvidia-macos-optc-ci) | NullMoth v3.0 混合 kext 构建 CI |
| NullMoth Audio | [emirercan3459](https://github.com/emirercan3459/nullmoth-nvidia-audio) | NVIDIA 音频支持 |
| nvmweb 备份 | [kir001684](https://github.com/kir001684-svg/nvmweb) | 驱动仓库 |
| nvidia-macos-driver（衍生/镜像） | [riyueGHB](https://github.com/riyueGHB/nvidia-macos-driver) [Abdelhameed123](https://github.com/Abdelhameed123/nvidia-macos-driver) | 非官方作者维护，为 nullmoth/nvidia-macos-driver 的备份/衍生仓库 |
| GPU Monitor | [moesuito](https://github.com/moesuito/gpu-monitor) | macOS 菜单栏 NVIDIA 监控 |
| nvoffload | [anoshmisiosdev](https://github.com/anoshmisiosdev/nvoffload) | Muxless 笔记本离屏渲染 |
| 3060 NVENC | [dixtdf](https://github.com/dixtdf/nvidia-macos-driver-3060-nvenc) | RTX 3060 H.264 NVENC 实验 |
| GreenMetal | [Johncall20](https://github.com/Johncall20/GreenMetal) | Maxwell GTX 960 Metal 实验 |
| OpenNVDA | [bdwithganesh](https://github.com/bdwithganesh/OpenNVDA) | RTX 4080 4K / Vulkan / NVDEC / Metal |
| RTXmacOC | [milcorix](https://github.com/milcorix/RTXmacOC) | 全版本 NVIDIA RTX 支持 |
| OpenCore+NullMoth CLI | [joseteo](https://github.com/joseteo/nvidia-macos-opencore) | Rust CLI 自动配置 |
| RTXDarwin | [OneDeadMachine-Dev](https://github.com/OneDeadMachine-Dev/RTXDarwin) | RTX 3060 开源驱动研究（Tahoe） |
| NVDAAL Driver | [gabrielmaialva33](https://github.com/gabrielmaialva33/NVDAAL-Driver) | RTX 40 系计算驱动（AI/ML） |
| Hackintosh-cuda | [GeekAudio](https://github.com/GeekAudio/Hackintosh-cuda) | Intel x86-64 macOS 上用 NVIDIA 跑本地大模型：llama.cpp + CUDA 兼容库 + NVK（RTX 3080 / 4060 Ti / 5080 / 5060） |
| nv-uefi-unlocker | [physicsdolphin](https://github.com/physicsdolphin/nv-uefi-unlocker) ★3112 | UEFI pre-driver：解锁 NVIDIA GPU（Win/Linux/Hackintosh） |
| tauri-silicon-driver | [storm6674](https://github.com/storm6674/tauri-silicon-driver) | NullMoth 内核模块的部署层：GUI 安装器 + 自动 OpenCore 注入 / VRAM 缩放 / 回滚 |
| gputemp-macos | [Game-5040](https://github.com/Game-5040/gputemp-macos) | 读取 Blackwell（RTX 50 系）笔记本 GPU 温度 |
| SidecarFix-NV | [KSLengYu](https://github.com/KSLengYu/SidecarFix-NV) | NullMoth 驱动下开启有线 Sidecar |
| SMCNvidiaGPU | [zzzyy678](https://github.com/zzzyy678/SMCNvidiaGPU) | VirtualSMC 插件：NVIDIA 温度/功耗传感器 |
| NVIDIA OpenGL 修复 | [as777-cyber](https://github.com/as777-cyber/hackintosh-nvidia-opengl-fix) | Hackintosh NVIDIA OpenGL 修复 |
| Mirra | [eiyuumiru](https://github.com/eiyuumiru/Mirra) | Hackintosh 上的 iPhone 镜像原生客户端 |
| hack-touchid | [hackintosh-user](https://github.com/hackintosh-user/hack-touchid) | Hackintosh 上的 Touch-ID 支持（客户端） |
| SimpleNvGpu | [ItzVyral](https://github.com/ItzVyral/SimpleNvGpu) | RTX 5070 Ti（Blackwell）实验驱动：IOKit kext + Metal→Vulkan 层 / macOS 26 |
| GT 710 Kepler Tahoe | [leonardo221](https://github.com/leonardo221/gt710-kepler-tahoe) | GT 710 2GB Kepler / Metal 2 / Tahoe 26.7.3 / AMFIPass 配置（葡语指南） |
| MX250 Pascal Metal | [nerimoe](https://github.com/nerimoe/pascal-macos) | MX250 (GP108) | 无头 Metal 计算 / 离屏渲染，Sequoia / Tahoe（单机实验） |
| intel-mac-cuda | [buyddy](https://github.com/buyddy/intel-mac-cuda) | Intel Mac / 黑苹果上用 NVIDIA RTX 跑 CUDA 本地模型：kext + 用户态固件服务 + macuda 分支（llama.cpp / whisper.cpp / stable-diffusion.cpp），v0.2.2 |
| ToshLLM | [engeldlgado](https://github.com/engeldlgado/toshllm) ★299 | Intel Mac + AMD 独显原生跑本地大模型（SwiftUI + Metal 加速，修 A 卡输出损坏与 PCIe 权重读取慢），macOS 14+ |
| ToshLLM Metal 分支 | [Simonoonn](https://github.com/Simonoonn/toshllm-metal) | 上游个人分支：AMD 平台黑苹果（R5 3600 + RX 6800 16GB）本地视频生成 MiniMax-H3 / Wan 2.2 5B，全中文界面 |
| PolyStrata-mc | [buyddy](https://github.com/buyddy/PolyStrata-mc) | PolyStrata strata-poly 推理引擎移植：RTX 30 系走 intel-mac-cuda，AMD GPU 负责 Metal 编码，实测 RTX 3090 |
| QEmac | [buyddy](https://github.com/buyddy/QEmac) | QEngine 1.7.4 移植：RTX 3090 上跑 Qwen4-35B-A3B，直连 CUDA shim |


### 无线网卡（WiFi）支持列表

各品牌无线网卡在 Hackintosh 下的驱动支持、功能特性及参考项目汇总。

#### 博通（Broadcom）

| 芯片型号 | 驱动方式 | 隔空接力 | 备注 |
| --- | --- | --- | --- |
| BCM94360Z4 | 原生（en0） | ✅ AirDrop / Handoff | 最成熟的 Hackintosh WiFi 方案，PCIe 转 M.2 网卡，淘宝大量现货 |
| BCM94360CD | 原生 | ✅ | 笔记本常见（MacBook），PCIe 转 USB 版本可外置使用 |
| BCM943602 | 原生 | ✅ | 较新芯片，部分 M.2 卡 |
| BCM94391 / BCM94360 系列 | 原生 | ✅ | 旧款 Mac 自带 |
| BCM 系列（其他） | 原生 | ⚠️ 部分支持 | 多数 BCM94xx 系列可被 AirPort 驱动识别 |

> **提示**：博通 BCM94360Z4 是黑果首选，支持完整 iMessage / AirDrop / Handoff / AirPlay 功能。

参考项目：

| 项目 | 链接 | 备注 |
| --- | --- | --- |
| BroadcomVTD-Tahoe | [kgp-macPro](https://github.com/kgp-macPro/BroadcomVTD-Tahoe) | 传统博通网卡在 AppleVTD/IOMMU 开启下的 Lilu 插件（Tahoe） |
| WiFiTahoeBridge | [hamedafra](https://github.com/hamedafra/WiFiTahoeBridge) | BCM4360 WiFi + AirDrop (AWDL) Lilu kext，无需 OCLP 根补丁 |

#### Intel

| 芯片型号 | 驱动方式 | 隔空接力 | 备注 |
| --- | --- | --- | --- |
| AX200 / AX201 / AX210 / AX211 | [AirportItlwm](https://github.com/OpenIntelWireless/itlwm) + [HeliPort](https://github.com/OpenIntelWireless/HeliPort) | ⚠️ AirDrop 受限 | 802.11ax，WPA2/WPA3，最常用 Intel M.2 方案 |
| BE200 / BE201（WiFi 7） | [AirportItlwm Tahoe 分支](https://github.com/kgp-macPro/AirportItlwm-Tahoe) / [Eric 分支](https://github.com/Ersiter/Eric-AirportItlwm) | ⚠️ 实验性 | Wi-Fi 7 / 6GHz，Tahoe 26 支持中 |
| 802.11ac（8260/8265 等） | AirportItlwm | ⚠️ | 802.11n/ac，较老但仍可用 |
| AX210S（PCIe） | AirportItlwm | ⚠️ | 无需放宽 Apple Secure Boot |

参考项目：

| 项目 | 链接 | 备注 |
| --- | --- | --- |
| OpenIntelWireless/itlwm | [链接](https://github.com/OpenIntelWireless/itlwm) | 官方 Intel WiFi 驱动仓库 |
| OpenIntelWireless/HeliPort | [链接](https://github.com/OpenIntelWireless/HeliPort) | Intel WiFi 客户端 |
| Eric-AirportItlwm | [Ersiter](https://github.com/Ersiter/Eric-AirportItlwm) | 802.11n ~ WiFi 7 (BE200/BE201) |
| AirportItlwm Tahoe | [kgp-macPro](https://github.com/kgp-macPro/AirportItlwm-Tahoe) | Tahoe + AppleVTD/IOMMU |
| AX210 AirDrop 修复 | [kevineduardo](https://github.com/kevineduardo/ax210-airdrop-awdl-hackintosh) | AirDrop/AWDL + BlueTool |
| Intel-AX210 指南 | [perez987](https://github.com/perez987/Intel-AX210-on-Sonoma-Sequoia-Tahoe) | AX210S PCIe 全版本 |
| ForbiddenItlwm | [retropineaple](https://github.com/retropineaple/ForbiddenItlwm) | Intel Wi-Fi AirDrop 实验 |
| AX200 蓝牙修复 | [iceworld009](https://github.com/iceworld009/ax200-bt-macos) | AX200 BT/AirDrop/Handoff/剪贴板 |
| AirportItlwm (Continuity) | [minhnhan-tran](https://github.com/minhnhan-tran/AirportItlwm) | 通用剪贴板 / Handoff / iPhone 热点 |
| IntelBTUnified | [laguillo](https://github.com/laguillo/IntelBTUnified) | Intel 蓝牙统一 kext（含固件） |
| AirportItlwm-Continuity | [YPuddin-Neko](https://github.com/YPuddin-Neko/AirportItlwm-Continuity) | 仅 Sequoia 15.2–15.8：AirportItlwm_Sequoia 2.5.13 走原生 IO80211Family V2 实现完整 AWDL 连续互通（免 OCLP 降级补丁）+ BlueToolFixup 2.7.4 |

#### MediaTek

| 芯片型号 | 驱动方式 | 隔空接力 | 备注 |
| --- | --- | --- | --- |
| MT7921 / MT7922 / RZ616 | [AirportMtkWlan](https://github.com/Arxusion/AirportMtkWlan) | ⚠️ 实验性 | 笔记本常见，Tahoe/Sequoia |
| MT7921 / MT7922 AWDL | [AirportMtk-AWDL](https://github.com/Arxusion/AirportMtk-AWDL) | ✅ | AirDrop / Continuity 支持 |
| MT7925 | [WTLWireless](https://github.com/watchthelight-labs/WTLNvidiaGfx) | ⚠️ | Muxless 笔记本 |
| MT7922 / RZ616（WiFi 6） | [YYavicWiFi](https://github.com/yusufcanyavic/YYavicWiFi) | ⚠️ 实验性 | 802.11ax / 2x2 / 160MHz，Sequoia + Tahoe |
| MT7921 蓝牙（Tahoe） | [MT7921-Bluetooth-Tahoe](https://github.com/sl520987456/MT7921-Bluetooth-Tahoe) | — | Foxconn 0489:E0CD，bluetoothd SRS 模式 |
| MT 蓝牙修复 | [WTLLegionBtFix](https://github.com/watchthelight-labs/WTLLegionBtFix) | — | bluetoothd 内存补丁（26.7.1/26.7.2） |

#### Realtek

| 芯片型号 | 驱动方式 | 隔空接力 | 备注 |
| --- | --- | --- | --- |
| RTL8188E / EUS（USB） | [RTL8188EAirport](https://github.com/zexry619/RTL8188EAirport) | ❌ | TP-Link TL-WN725N，IO80211 原生 |
| RTW89 系列 | [AirPort_RTW89](https://github.com/FranciumOS-org/AirPort_RTW89) | ❌ | 通用 RTW89 kext |
| RTL88xx | [Airport_RTW88](https://github.com/xnoah222/Airport_RTW88) | ❌ | 原生 AirPort 驱动 |
| RTL8188CU（D-Link DWA-121） | [Panther 驱动](https://github.com/invartam/driver-dwa121-macx-panther) | ❌ | 老款 USB 网卡 |
| RTL8814AU（USB） | [RTL8814Native](https://github.com/DrogaBox/RTL8814Native) | ⚠️ 实验性 | macOS 26，软件 AWDL 支持 AirDrop |
| Realtek 通用（IO80211） | [AirPort-RTW](https://github.com/JoMei9019-real/AirPort-RTW) | ❌ | 原生 IO80211 驱动 |
| RTLAirLink（RTL8xxx） | [xnpty](https://github.com/xnpty/RTLAirLink) | ✅ 实验性 | 首个 Realtek 原生 AirDrop / AWDL 实现 |
| RTL8821CE 蓝牙（Tahoe） | [RealtekBluetoothFirmware](https://github.com/Yangcheng811/RealtekBluetoothFirmware-RTL8821C) | — | 13D3:3558 固件加载 kext |
| Realtek / Intel 蓝牙（Broadcom 特性）| [BroadTek](https://github.com/FranciumOS-org/BroadTek) | ✅ 实验性 | Lilu 插件把 Realtek/Intel BT 伪装成 Broadcom，AirDrop/Handoff + 0.3.0 起支持 Apple Watch 解锁，Tahoe 26.7 |

#### Atheros / Qualcomm

| 芯片型号 | 驱动方式 | 隔空接力 | 备注 |
| --- | --- | --- | --- |
| AR946x / AR5Bxx 系列 | [SimpleATH](https://github.com/albertovillaosorno/SimpleATH) | ❌ | PCIe，实验性 |
| QCA61x4A（QCA6174A / QCNFA344A） | [Kext Suite](https://github.com/Tangerinne0/hackintosh-qca61x4a-kexts) | ❌ | Ath10kMac 全套（ath10k Linux 端口移植，168C:003E），Recovery 安装器内可用 Wi-Fi，Sonoma 14 / Sequoia 15+ |
| QCA6174A（168c:003e / 0cf3:e007） | [AirportQCA6174](https://github.com/honesty-i-dont-know/QCA6174A-Wireless) | ❌ | 原生 Wi-Fi + 蓝牙驱动 + QCASleepHelper 睡眠助手，PCIe 168c:003e / Dell 1028:0310，Tahoe 26.7.5 / OC，实验性 |
| WCN7850 / FastConnect 7800 | [qwz-macos](https://github.com/f0xeri/qwz-macos) | ❌ | OpenBSD 移植 |
| WCN7850（WiFi+BT+AirDrop） | [WCN7850-macOS](https://github.com/Marc051297/WCN7850-macOS) | ⚠️ 实验性 | AirportWCN7850 + BluetoothWCN7850，Tahoe |
| WCN6855 / FastConnect 6900（QCNFA765） | [WCN6855-macOS](https://github.com/tianang051-art/WCN6855-macOS) | ✅ 实验性 | AirportWCN6855 + BluetoothWCN6855，原生 awdl0 / Tahoe |

#### 其他

| 芯片/项目 | 链接 | 备注 |
| --- | --- | --- |
| 小米 8265 AWDL 修复 | [baggioyfan](https://github.com/baggioyfan/xiaomi-mi-air-13.3-2017-airportitlwm-awdl) | Intel 8265 AirportItlwm + AWDL |
| AhCheck | [usernocta](https://github.com/usernocta/AhCheck) | 原生 Hackintosh 诊断/修复工具：kext 检查 |
| awdl-monitor | [Harshshah6](https://github.com/Harshshah6/awdl-monitor) | 监控 awdl0 / AirDrop / Continuity |
| TCC-Access | [RizkiIqbal02](https://github.com/RizkiIqbal02/TCC-Access) | AMFI 关闭时的 TCC 权限 GUI 管理 |
| tcc-helper | [GeekAudio](https://github.com/GeekAudio/tcc-helper) | AMFI 关闭（amfi=0x80）时按 Info.plist 反推权限并写入 TCC 数据库，绕过权限弹窗 |
| fakedAMFI | [awesomenull-dev](https://github.com/awesomenull-dev/fakedAMFI) | 无 AMFI 时让 TCC 正常工作 |
| HackintARM | [HackSucks](https://github.com/HackSucks/HackintARM) | ARM64 Hackintosh |
| Armito | [SoulDotPrime](https://github.com/SoulDotPrime/Armito) | 跨架构二进制翻译 / 固件互操作（目标 Apple M3 on x86-64，实验） |
| ryzenstatus-utils | [DrogaBox](https://github.com/DrogaBox/ryzenstatus-utils) | 菜单栏 Ryzen 状态 + 灵动岛 |
| EgisTec 0570 指纹采集 | [huangjie2023](https://github.com/huangjie2023/egis0570-macos) | EgisTec 1c7a:0570 指纹采集工具 |
| Goodix 27c6:5125 指纹 | [brkbrlz16](https://github.com/brkbrlz16/HackintoshFP) [GUI 面板](https://github.com/brkbrlz16/HackintoshFPGUI) | 华为 MateBook 16 指纹：fppair 自建 PSK + TLS 1.2 会话 + 80x64 采图（Tahoe）；GUI 需 hfpd ≥ 0.13 |
| MXC6655 加速度计 | [maxwell-feng](https://github.com/maxwell-feng/MXC6655) | MXC6655 IOKit 驱动 + 自动屏幕旋转 |
| ACP6x PDM 麦克风 | [Game-5040](https://github.com/Game-5040/acp6x-pdm-macos) | AMD ACP6x 数字麦克风 kext + HAL 插件 |
| Sidecar x264 补丁 | [batqwq](https://github.com/batqwq/hackintosh-sidecar-x264) | 无线 Sidecar 的 libx264 用户态补丁 |
| s5usbkill | [Game-5040](https://github.com/Game-5040/s5usbkill-macos) | 关机后 USB 又上电的 kext 修复 |
| BtRpaFix | [KSLengYu](https://github.com/KSLengYu/BtRpaFix-kext) | 修 Apple Watch BLE RPA / PHY（非 Apple 蓝牙） |
| Framework 13 Pro 文档 | [lems-hardware](https://github.com/lems-hardware/lhl-hackintosh-docs) | Framework 13 Pro 黑苹果记录 |
| AX210 PCIe 全版本 | [perez987](https://github.com/perez987/Intel-AX210-on-Sonoma-Sequoia-Tahoe) | 无需 OCLP |
| OCLP 博通 + Intel 混合 | [kgp-macPro](https://github.com/kgp-macPro/OCLP-CustoMac) | 现代 WiFi 支持 |
| 隔空接力诊断工具 | [IAmLegionVaal](https://github.com/IAmLegionVaal/macOS-Bluetooth-AirDrop-and-Continuity-Troubleshooter) | 排障工具 |
| AWDL 开关面板 | [Microburo](https://github.com/Microburo/awdl-toggle) | 控制 AirDrop 延迟 |
| FeatureUnlock-Tahoe | [kgp-macPro](https://github.com/kgp-macPro/FeatureUnlock-Tahoe) | 解锁 AirPlay 屏幕镜像（芯片无关） |
| OpenKext CLI | [openkext](https://github.com/openkext/cli) | 从 OpenKext 目录查找/校验/安装 kext 到 OpenCore |
| ocboot EFI 合集 | [ocboot](https://github.com/ocboot) | 按品牌/系列拆分的 OpenCore EFI 配置仓库（ThinkPad X1/T/E/P/W、Lenovo Legion/天逸/昭阳/小新/YOGA、HP 战/星/ZBook、MSI、华为 等 40+ 个系列） |
| HackMate | [hackmatelabs](https://github.com/hackmatelabs/hackmate) | 自动创建可启动 OpenCore Hackintosh U 盘，无需手动编辑 config.plist |
| OCforge | [kevinisgoated24](https://github.com/kevinisgoated24-spec/OCforge) | CLI + 桌面 GUI，按描述生成 OpenCore EFI |
| HackicLab | [SLEP-KOMP](https://github.com/SLEP-KOMP/HackicLab) | Windows 下 GUI 构建 OpenCore Hackintosh EFI（硬件扫描 + ocvalidate 校验） |
| Hackintosh-for-All-Computers | [yusufklncc](https://github.com/yusufklncc/Hackintosh-for-All-Computers) | macOS 镜像 + 通用 OpenCore EFI 合集 |
| Hackintosh-Toolkit-CN | [WenQiangStudio](https://github.com/WenQiangStudio/Hackintosh-Toolkit-CN) | 黑苹果工具包：办公/游戏/全能本/服务器四类机型完整教程（OpCore-Simplify + gibMacOS） |
| OpCore-OneClick | [redpersongpt](https://github.com/redpersongpt/OpCore-OneClick) | 一键为兼容的笔记本/PC 生成 OpenCore Hackintosh |
| OpCore-Simplify | [lzhoang2801](https://github.com/lzhoang2801/OpCore-Simplify) | 按硬件自动生成 OpenCore EFI（★7.9k） |
| OCAuxiliaryTools | [minhnhan-tran](https://github.com/minhnhan-tran/OCAuxiliaryTools) | config.plist 编辑器（Qt）+ EFI Builder / SIP 计算 |
| macos-iso-builder | [LongQT-sea](https://github.com/LongQT-sea/macos-iso-builder) | GitHub Actions 直连 Apple 生成可启动安装 ISO/DMG（★3.4k） |
| Hackintool | [benbaker76](https://github.com/benbaker76/Hackintool) | 原 headkaze/Hackintool 迁址，黑苹果工具瑞士军刀（★3.6k） |
| OCLP4Hackintosh | [5T33Z0](https://github.com/5T33Z0/OCLP4Hackintosh) | OCLP 在 Intel 黑苹果上打补丁的简明指南 |
| HP ProBook / EliteBook Package Creator | [chris1111](https://github.com/chris1111/HP-Probook-EliteBook-Package-Creator
| ThinkStation P360 (RTX 3080) | [dsk320](https://github.com/dsk320/Hackintosh-Research) | Intel 台式机 macOS + RTX 3080 GPU 实验 |-OC) | HP ProBook/EliteBook 专用 OC 包生成器 |
| OC Theme Studio | [huangjinkun2006](https://github.com/huangjinkun2006/oc-theme-studio) | 原生 macOS OpenCore 主题编辑器（Swift/AppKit，含启动模拟） |
| Champollion | [Sparta11102](https://github.com/Sparta11102/Champollion) | 反向 Rosetta：在 Intel 上跑 ARM64 应用 |
| Stambha | [garvitsurana271](https://github.com/garvitsurana271/stambha) | 在普通 Intel / AMD 机器上翻译运行原生 Apple-silicon macOS，NVIDIA 显卡加速，★249（实验性） |
| cross-metal-to-nvk | [NoahSizemore](https://github.com/NoahSizemore/cross-metal-to-nvk) | CrossOver 走 NVK 原生路径（NVIDIA + 游戏） |
| OpenCore_Patch_Build | [wjz304](https://github.com/wjz304/OpenCore_Patch_Build) | OpenCore Mod 自动构建 |
| HackintoshBar | [AllanLny](https://github.com/AllanLny/HackintoshBar) | 菜单栏一键检查/更新 WhateverXe 等 kext |
| AMD PMU/SMU 监控 | [RuyimgByCN](https://github.com/RuyimgByCN/amd-power-gadget-macos) | 原生 macOS x86_64 AMD 功耗/时钟/温度 + Zen PMU/SMU 监控 |
| ZJS5 OpenCore 关机修复 | [ZaydelJmz](https://github.com/ZaydelJmz/ZJS5-OpenCore-Shutdown) | macOS 关机后自动重启的实验性双 kext 修复 |
| Kext-Viewer | [maddog860](https://github.com/maddog860/Kext-Viewer) | 轻量查看当前已加载 kext 列表 |
| hackintosh-electron-igpu-fix | [whoissava](https://github.com/whoissava/hackintosh-electron-igpu-fix) | AMD 核显下修 Electron 应用（Discord/Slack/VSCode）花屏：生成关闭 GPU 加速的启动器 |
| LOQ-Vantage | [xnpty](https://github.com/xnpty/LOQ-Vantage) | 联想 LOQ / Legion 原生 macOS 硬件控制中心 + 无卡顿遥测 |
| hackintosh-opencore-builder | [fajrisilmi6-prog](https://github.com/fajrisilmi6-prog/hackintosh-opencore-builder) | OpenCore EFI 生成 Agent Skill：硬件审计 + SSDT + 两阶段 EFI |
| IntelGate | [kaptenamv](https://github.com/kaptenamv/IntelGate) | Intel Mac 安装器辅助：检测型号、推荐 macOS 版本、制作启动 U 盘（MIT 免费） |
| Corpnewt-Utilities-Downloader2 | [LAbyOne](https://github.com/LAbyOne/Corpnewt-Utilities-Downloader2) | Corpnewt 工具链下载器 |
| huawei-battery-macos | [matczaak](https://github.com/matczaak/huawei-battery-macos) | 华为笔记本电池健康维护 |
| hack-touchid | [hackintosh-user](https://github.com/hackintosh-user/hack-touchid) | Hackintosh Touch-ID 支持 |
| S0ixStandby | [labrouss](https://github.com/labrouss/S0ixStandby) | kext：修现代待机 S0ix |
| XHUB-Mapper | [5T33Z0](https://github.com/5T33Z0/XHUB-Mapper) | ACPI 方式 USB 端口映射 |
| VPXFixUp | [medkintos](https://github.com/medkintos/VPXFixUp) | VideoToolbox 硬件编码 Lilu 插件 |
| YT6801（Motorcomm） | [MiniYv](https://github.com/MiniYv/yt6801-for-macOS) | Motorcomm YT6801 有线网卡 DriverKit 驱动 |
| OpCore XHUB Studio | [yankuro025](https://github.com/yankuro025/OpCore-XHUB-Studio) | 一体化工具：OpenCore EFI 自动生成 + XHUB USB 端口映射（免 kext）+ DSDT 分析 + 实机硬件扫描 |
| Eric-BlueToolFixup | [Ersiter](https://github.com/Ersiter/Eric-BlueToolFixup) | Intel 蓝牙补丁（macOS 14–27）：AirDrop 发现 / 即时热点 / AirPods A2DP + 空间音频，Eric-AirportItlwm 配套 |
| GlassMonitor | [iceunlim](https://github.com/iceunlim/hardware-monitor) | macOS 26 菜单栏硬件监控：Liquid Glass 面板，免 root 读取传感器 |
| ASUSControl | [ixboss](https://github.com/ixboss/asus-control-macos) | ASUS ROG / TUF 笔记本原生控制套件：性能模式 + EC 风扇曲线 + 电池限充 + 背光，Armoury Crate 替代 |
| AccelVK | [Tesget512](https://github.com/Tesget512/AccelVK) | AMD 显卡纯用户态 Vulkan 1.4 驱动（Mesa RADV + ACO），零 Metal、零 kext |
| SyStats | [Syuhadak27](https://github.com/Syuhadak27/SyStats) | 菜单栏电源遥测 + 电池限充（YogaSMC / ThinkVPC）+ EFI / ACPI 检查 |
| yoga-fp（Yoga 920 指纹） | [isaacmateosv](https://github.com/isaacmateosv/yoga920-fingerprint-macos) | Synaptics / Validity 06cb:0081 指纹：锁屏 + sudo + 密码填充（Tahoe，全 SIP） |
| RidgeKey synatlsmoc（Synaptics 06cb:00d4 指纹） | [lppsuixn](https://github.com/lppsuixn/RidgeKey-synatlsmoc-00d4) | Synaptics Tudor Match-In-Sensor 06cb:00d4：libfprint synatlsmoc 移植版 + RidgeKey GUI，锁屏解锁 / sudo 授权 / 密码填充（与 Windows Hello 共存） |
| Reims-Go | [Nwflower](https://github.com/Nwflower/Reims-Go) | Windows 端一键跑 GPU 加速 macOS 虚拟机（QEMU + reims-vgpu / Vulkan vGPU + WHPX），macOS Tahoe 26，需 Vulkan 独显（当前实测 NVIDIA RTX）+ 16 GB RAM + 150 GB 空间，★2.7k（虚拟化方案，非实机安装） |
| SimpleHDA | [laobamac](https://github.com/laobamac/SimpleHDA) | macOS Tahoe 及以上 HDA 音频驱动：Lilu → SimpleHDA，内置 AppleALC 配置 + VoodooHDA 通用后端，HAL 自动检测 + 41 种设备名本地化 |
| OC-Little Translated | [5T33Z0](https://github.com/5T33Z0/OC-Little-Translated) | OC-Little ACPI 热补丁样例与指南的中文翻译版（OpenCore ≤ 1.0.9 / macOS ≤ 26.x） |
| hackintosh-keyboard-fix | [s17765152890-gif](https://github.com/s17765152890-gif/hackintosh-keyboard-fix) | Caps Lock 只管大小写 + 轻点左 Shift 切换中英文（macOS 15.8.1 简体拼音验证） |
| GenSMBIOS | [corpnewt](https://github.com/corpnewt/GenSMBIOS) | 生成 SMBIOS 三码（MLB / ROM / SystemSerialNumber / SystemUUID）的 Python 脚本，基于 acidanthera/macserial，装机必备 |
| Continuity Camera 能力补丁 | [Game-5040](https://github.com/Game-5040/continuity-camera-caps) | macOS 26 非 T2 / 非 Apple Silicon 下开启 Continuity Camera（用户态 shim，无 kext、不改 SIP），USB 与 AWDL 均可用 |
| GiMATE for macOS | [Luminous418](https://github.com/Luminous418/Gimate-MacOS) | 技嘉 GAMING A16（GA6H）原生控制中心替代：键盘 RGB / 风扇曲线 / 充电限制 / 显示 MUX / 传感器，逆逆向 GiMATE.dll（WIP） |
| AMDRM | [buyddy](https://github.com/buyddy/AMDRM) | 临时把 FairPlay DRM 交给 AMD 独显：`amdrm.sh on/off` 切换，Safari Netflix S7706 修复，免 boot-args / kext / 关 SIP |
| universal-macos-hidpi | [yuanshuai2017](https://github.com/yuanshuai2017/universal-macos-hidpi) | 一键解锁系统设置里的原生 Retina 缩放方块，支持 WhateverGreen / IntelXeFB（Arc 130V/140V）与多屏 |
| hackintosh-agent-skills | [momochisoundpost](https://github.com/momochisoundpost/hackintosh-agent-skills) | 6 个 Agent Skills 封装十余年装机经验：机型匹配 / EFI 挖掘清理 / 启动日志排障 + Python OpenCore/Clover 工具链 |
| HackinMac-Tool | [minhnhan-tran](https://github.com/minhnhan-tran/HackinMac-Tool) | OCAT 衍生的 Qt config.plist 编辑器 + EFI Builder |
| RyzenXHCIBootFix | [brkbrlz16](https://github.com/brkbrlz16/RyzenXHCIBootFix) | kext：修 AMD Ryzen APU 随机开机冻结（xHCI 控制器交接，无需 Lilu，替代失效的 GUX-RyzenXHCIFix） |
| PC711Probe | [hrx114514x](https://github.com/hrx114514x/PC711Probe) | Lilu 插件：修 SK hynix PC711/BC711/BC511、Samsung PM991 的 IONVMeFamily Identify 超时 panic（macOS 26 原生识别则不加载） |
| PCM Power Gadget for macOS | [RuyimgByCN](https://github.com/RuyimgByCN/pcm-power-gadget-macos) | 基于 Intel PCM 的原生功耗 / 频率 / 温度 / 性能监控（macOS 12–26） |
| IOAudioHDA | [chris1111](https://github.com/chris1111/IOAudioHDA) | 原生 HD Audio 单 kext（bootloader 注入，非 Lilu 插件，无需 AppleALC / alcid），macOS 11–27 |
| CirrusAudioFixup | [hoaug-tran](https://github.com/hoaug-tran/CirrusAudioFixup) | Cirrus Logic 智能功放（Smart Amp）kext，macOS 14+ |
| SharpScaler | [ConradZn](https://github.com/ConradZn/SharpScaler) | PrismUI V3 原生 HiDPI & Intel Pipe Scaler 工作室：任意屏 2× HiDPI / SKL-KBL-CFL-ICL 硬件缩放 / macOS 13–26 |
| RTL8852AU-macOS | [ozzylac](https://github.com/ozzylac/RTL8852AU-macOS) | Realtek RTL8852AU/RTL8832AU USB 无线网卡 kext（linux rtl8852au 移植）+ 菜单栏 App，macOS 26 |
| kraken-mac | [zreedeecom](https://github.com/zreedeecom/kraken-mac) | NZXT Kraken Z53/Z63/Z73 一体式水冷风扇 / 水泵 / LCD 控制（Rust 原生服务） |
| EM7430 macOS Cellular | [ppphp2218](https://github.com/ppphp2218/em7430-macos-cellular) | Sierra EM7430 4G WWAN 用户态蜂窝驱动栈：MBIM/NCM + AT 遥测 + 短信收发 |
| AMDRyzenLPMEnabler | [brkbrlz16](https://github.com/brkbrlz16/AMDRyzenLPMEnabler) | kext：让 macOS 低电量模式在 AMD Ryzen 上真正生效（切 EPP） |
| AlienFanSuite | [GeLith](https://github.com/GeLith/AlienFanSuite) | 戴尔 / Alienware 全系风扇控制套件：AlienFan.kext（ACPI/WMI WMAX 直读 EC）+ FanControl GUI |
| USBInjectAll | [kaoskinkae](https://github.com/kaoskinkae/USBInjectAll) | RehabMan USBInjectAll 的 Tahoe 维护分支（0.7.5 构建 + CorpNewt 补丁） |
| YMTC PC41Q DriveKit | [QAQxiaoyu14](https://github.com/QAQxiaoyu14/ymtc-pc41q-drivekit) | 长江存储 PC41Q（1E49:1081）在 macOS 恢复界面不可识别的分析 + 驱动尝试包 |
| Mechrevo Toolbox | [Lawrence629](https://github.com/Lawrence629/mechrevo-toolbox) | 机械革命原生 macOS 硬件控制中心（键盘 / 风扇 / 性能模式，参考 thinkbook-toolbox） |
| Hacki-Forge | [KTApex](https://github.com/KTApex/Hacki-Forge) | Windows 端 OpenCore EFI 自动构建 + 全功能原生 macOS 选择器 + 可启动恢复 U 盘制作 |
| STAY-hackintosh | [STAy](https://github.com/Everywhere-of-STAy/STAY-hackintosh) | Windows 端 OpenCore EFI 生成与管理工具（WinUI 3 单文件版，内置 .NET 8 / Python 运行时） |
| RTL8192EEAirport | [macslopper](https://github.com/macslopper/RTL8192EEAirport) | Realtek RTL8192EE 有线网卡原生 kext（macOS 26 Tahoe） |
| MT7927 / MT6639 驱动 | [zzzyy678](https://github.com/zzzyy678/mt7927-macos-driver-kit) | MediaTek MT7927 Wi-Fi 7 + MT6639/MT7925 蓝牙驱动源码（x86_64 macOS，Native 组件接入 Wi-Fi 系统） |
| USBPortMapper | [akom1976](https://github.com/akom1976/USBPortMapper) | OpenCore Hackintosh 原生 USB 端口映射工具（IORegistry 实时高亮 + 成对 USB 配对） |
| ryzenpm | [tarikkemalyanik](https://github.com/tarikkemalyanik/ryzenpm) | AMD Ryzen 黑苹果 CLI 工具：Core Performance Boost + 低功耗 P-state 切换（免 root） |
| IrisXeMetal-Driver-macOS | [zep245](https://github.com/zep245/IrisXeMetal-Driver-macOS) | Tiger Lake Iris Xe（8086:9a49）从零实现的 macOS 核显驱动（Metal 加速 + 显示合成），macOS 15/16 |
| sidecar-fit-macos | [Game-5040](https://github.com/Game-5040/sidecar-fit-macos) | macOS 26 Tahoe + NullMoth 下 Sidecar 虚拟显示器 HiDPI 布局守护（全屏/Sidebar/Touch Bar 自动恢复） |
| Hackintosh Audio Guide | [kaoskinkae](https://github.com/kaoskinkae/Hackintosh-Audio-Guide) | macOS Tahoe 12 月 Intel HDA 五种音频方案横向评测与安装指南 |
| STAY-opencore-tool | [STAy](https://github.com/Everywhere-of-STAy/STAY-opencore-tool) | 基于 OCAuxiliaryTools 重构的 WinUI 3 OpenCore 配置工具（STAY 黑苹果工具系列） |
| GarnetRX | [InSnh-Gd](https://github.com/InSnh-Gd/GarnetRX) | AMD RDNA 4 (RX 9000) macOS 26 Tahoe 驱动 |
| VirtualT2-Synaptics-TouchID | [RumiDaNeko](https://github.com/RumiDaNeko/VirtualT2-Synaptics-TouchID) | Apple T2 逆向与裸机模拟原型（Synaptics TouchID 指纹） |
| HPECWake | [bangmaple](https://github.com/bangmaple/HPECWake) | HP ProBook 4 G1i EC 唤醒 / 电源键 / AC 重放 kext |
| SMCHPSensors | [bangmaple](https://github.com/bangmaple/SMCHPSensors) | HP ProBook 4 G1i 传感器 VirtualSMC 插件 |
| xnu-nvg | [TheFormidable](https://github.com/TheFormidable/xnu-nvg) | NVIDIA 专有驱动栈直跑 XNU 内核（RTX 5050 Blackwell，免改驱动） |
| efi-magic-fix | [cmalf](https://github.com/cmalf/efi-magic-fix) | 一键修复损坏 / 占满的 EFI 分区（仅用 macOS 自带工具） |
| oc-scanpolicy-generator | [cmalf](https://github.com/cmalf/oc-scanpolicy-generator) | 生成 OpenCore ScanPolicy 值的 shell 脚本 |
| AMDXHCIPreflight | [Emilelu](https://github.com/Emilelu/amdxhci-preflight) | AMD 平台 xHCI 开机卡死 preflight kext |
| MX350 macOS Driver | [meqinxi-hub](https://github.com/meqinxi-hub/mx350-macos-driver) | MX350 (Pascal GP107) 实验性核显驱动工作区 |
| MacButler | [yimaochem](https://github.com/yimaochem/MacButler) | 黑苹果 / 白苹果 macOS 系统管理与硬件控制工具 |
| Yoga Hub | [isaacmateosv](https://github.com/isaacmateosv/yoga-hub) | Yoga 920 菜单栏一体工具：电池养护 / 指纹解锁 / 自适应亮度 / 自动旋转 |
| PadGlisse | [ouali-code](https://github.com/ouali-code/amazon-basics-touchpad-macos) | Amazon Basics USB-C 有线触摸板 macOS 驱动 |
| Mirra | [eiyuumiru](https://github.com/eiyuumiru/Mirra) | iPhone Mirroring 原生 macOS 伴侣应用 |
| WCN6855-macOS | [tianang051-art](https://github.com/tianang051-art/WCN6855-macOS) | Qualcomm WCN6855 Wi-Fi 6 + 蓝牙 + AirDrop 原生驱动（Tahoe，无需 OCLP） |
| RemoteKey | [bangmujer](https://github.com/bangmujer/remotkey-ios) | iPhone 变身为 Mac 鼠标键盘 |
| EFI Theme Manager | [burakceyy](https://github.com/burakceyy/efi-theme-manager) | Linux 下管理 Clover / OpenCanopy 主题 |
| MacInfo | [iTGower](https://github.com/iTGower/MacInfo) | macOS 硬件信息查看工具（arm64 / x86_64） |
| HardwareHub | [Caozl9021](https://github.com/Caozl9021/HardwareHub) | Clevo 模具硬件监控与风扇温控套件（ClevoFanProbe.kext + hardwarehubd） |
| Hackintosh EFI Configurator | [SingGin116](https://github.com/SingGin116/HackintoshEFIConfigurator) | 纯 Python 标准库 EFI 配置 Web 工具（零第三方依赖） |
| QBoot | [qmjy592](https://github.com/qmjy592/QBoot-Hackintosh) | 轻量级独立引导管理器（Intel Mac / x86 兼容机） |
| XeGfx-intel-drivers | [rodgod-rr](https://github.com/rodgod-rr/XeGfx-intel-drivers) | Linux i915 驱动运行在 macOS 内核，替代 WhateverXe，Metal 经 Mesa Vulkan (ANV) |
| Ice-Lake-Audio | [ItzKazuki](https://github.com/ItzKazuki/Ice-Lake-Audio) | Infinix INBOOK X2 (Ice Lake-LP) SOF 音频驱动：扬声器 + 3.5mm 耳机 / ES8336 codec |
| IntelBTIdle | [brkbrlz16](https://github.com/brkbrlz16/IntelBTIdle) | Intel USB 蓝牙 idle suspend Lilu 插件（macOS Monterey–Tahoe），可同时挂起 USB 摄像头 |
| HuaweiSMC | [brkbrlz16](https://github.com/brkbrlz16/HuaweiSMC) | 华为 MateBook 16 (Ryzen 7 5800H) 硬件功能 kext：热键 / Fn / 风扇传感器 / 充电控制 / 电源键 |
| QCA9377-Monterey | [sahilyadav3616](https://github.com/sahilyadav3616/QCA9377-Monterey) | Qualcomm Atheros QCA9377 Wi-Fi + 蓝牙 macOS Monterey 12 实验套件 |
| UniXNU-latitude-7455 | [haol666](https://github.com/haol666/UniXNU-latitude-7455) | Dell Latitude 7455 上 Snapdragon X Elite 原生 macOS 27.3 (arm64e) bring-up |
| ocvalidate-action | [brokeyourbike](https://github.com/brokeyourbike/ocvalidate-action) | GitHub Action：自动运行 ocvalidate 校验 OpenCore config.plist |
| OpCore-XHUB-Studio | [yankuro025](https://github.com/yankuro025/OpCore-XHUB-Studio) | Python 跨平台 config.plist 编辑器 + EFI 构建器（macOS / Windows / Linux） |
| Macdows-Switcher | [ShirokoTvT](https://github.com/ShirokoTvT/Macdows-Switcher) | Windows 托盘 + macOS 菜单栏双端启动目标选择器（OpenCore 双系统） |
| ForbiddenItlwm-AC8260 | [xSiwy](https://github.com/xSiwy/ForbiddenItlwm-AC8260) [链接](https://github.com/retropineaple/ForbiddenItlwm) | Intel Dual Band Wireless-AC 8260 AWDL 双向 + Wi-Fi 2.4/5 GHz（hal_iwm） |
| Z890USB4 | [daliansky](https://github.com/daliansky/ASUS-TUF-GAMING-Z890-PLUS-WIFI-Hackintosh) | Z890 Arrow Lake-S 原生 Thunderbolt 4 / USB4 kext：40 Gb/s 双通道、PCIe 隧道、System Information 原生识别（SPThunderboltDataType） |
| OpenUSB4 | [yuanshuai2017](https://github.com/yuanshuai2017/OpenUSB4) | Intel 核显原生 USB4 / TB4 驱动（SW CM kext，Tiger Lake – Core Ultra Series 2/3，Lunar Lake 实测 Tahoe 26.7.3） |
| VCPHWUnlock | [GaryOAO](https://github.com/GaryOAO/VCPHWUnlock) | Lilu 插件：为无 T2 的 MacPro7,1 / iMacPro1,1 + AMD Navi 解锁本地 HEVC 硬件编码（Sidecar / AirPlay） |
| OpenCore_NO_ACPI_Build | [wjz304](https://github.com/wjz304/OpenCore_NO_ACPI_Build) | OpenCore Mod 自动构建（★107） |
| MHelper | [FranciumOS-org](https://github.com/FranciumOS-org/MHelper) | GHelper 的 macOS 版：ASUS 笔记本性能模式 / 风扇 / 电池限充 / RGB 背光（菜单栏 App，配合 AsusSMC） |
| TheHackintosher | [akom1976](https://github.com/akom1976/TheHackintosher) | 原生 macOS 诊断 App：Intel/AMD 黑苹果七模块硬件扫描 + 修复建议 |
| hackperfect | [riftaway7-code](https://github.com/riftaway7-code/hackperfect) | 终端诊断工具：自动扫描驱动 / USB 端口 / OC 配置 / 图形 / 电池睡眠，修复被固件隐藏的 USB 端口与低电量模式 |
| oneclickmac | [nathanaellbc](https://github.com/nathanaellbc/oneclickmac) | Windows 端一键安装 macOS：检查硬件 / 下载系统 / 写 OpenCore U 盘 |
| Nullmoth-Liberator-Manual-Install | [Litemint09](https://github.com/Litemint09/Nullmoth-Liberator-Manual-Install) | NullMoth Golden Gate 手动安装脚本 |
| AirportMarvell | [Xiufeng-dev](https://github.com/Xiufeng-dev/AirportMarvell) | Marvell AVASTAR 88W8897 原生 Wi-Fi 驱动：Surface Pro 4 实测，按 macOS 12–26 分版构建（PCIe 11ab:2b38） |
| Windows Hello 支持 | [SukrutMannari](https://github.com/SukrutMannari/Hackintosh-Windows-Hello-Support) | Glance V2 改版 + USB IR 传感器检测，IR 人脸解锁（pam_face）/ macOS 15+ |
| SmoothBacklight | [alessandroamodei90-code](https://github.com/alessandroamodei90-code/SmoothBacklight) | Lilu 插件：背光亮度渐变过渡，仅加载 Tahoe（25G429）内核，配合 WhateverXe |
| GXFP5130-macOS | [alessandroamodei90-code](https://github.com/alessandroamodei90-code/GXFP5130-macOS) | 华为 MateBook D16 2024 电源键 Goodix GXFP5130 指纹：EC mailbox kext + SSDT + PAM，sudo / 锁屏解锁（非 Touch ID） |
| penbridge | [nerdjb](https://github.com/nerdjb/penbridge) | Wacom I2C 触屏压感 / 倾斜修复（056A:5215），补 VoodooI2C HID 描述符派发 |
| BlueToolFixupAPFSVerifyFixup | [zjr-attention](https://github.com/zjr-attention/BlueToolFixupAPFSVerifyFixup) | Lilu 插件：修正 BlueToolFixup 内存补丁导致的代码签名 / APFS 校验失败，Sonoma–Tahoe x86_64 |
| WakeKeyPressFix | [brkbrlz16](https://github.com/brkbrlz16/HackintoshWakeKeyPressFix) | 修复 DarkWake 卡住：唤醒后自动点亮屏幕，Tahoe 26.7.1 实测（MateBook 16 / 5800H） |
| X1EControlBar | [iicto](https://github.com/iicto/Lenovo-Yoga-Slim-7x-X1EControlBar) | Yoga Slim 7x（X1E-78-100）菜单栏控制中心：PMIC 限充 / 温控 / PLD 曲线 / 四扬声器音效 / AI 降噪麦 |
| X1EAudio-MicNS | [iicto](https://github.com/iicto/X1EAudio-MicNS) | Yoga Slim 7x 四扬声器 DSP V2.1 + RNNoise AI 降噪麦 HAL 驱动（macOS 27.3） |
| HP-Monitor | [bangmaple](https://github.com/bangmaple/HP-Monitor-macOS) | HP ProBook 4 G1i（Arrow Lake / Arc 140T）菜单栏监控：CPU/GPU/功耗/温度/风扇 + HP 5MP HD 虚拟摄像头 |
| D-LinkUtility-Package | [chris1111](https://github.com/chris1111/D-LinkUtility-Package) ★92 | MediaTek/Ralink USB 无线网卡驱动包（MT7601/MT7610/RT5370/RT2870 等），macOS Catalina 10.15 – Tahoe 26，含 Wifi-Utility 管理工具 |
| WirelessAdapterCloverBigSur | [chris1111](https://github.com/chris1111/WirelessAdapterCloverBigSur) ★60 | Realtek 802.11n/ac USB 无线网卡驱动包，macOS Big Sur 11 – Tahoe 26，含管理工具 |
| WiFi-Mode-Switcher | [ammarsi274](https://github.com/ammarsi274/WiFi-Mode-Switcher) | Intel Wi-Fi itlwm / ForbiddenItlwm 一键切换工具（脚本 + 双击 app） |
| Mechrevo Toolbox (Baichun-Song) | [Baichun-Song](https://github.com/Baichun-Song/mechrevo-toolbox) | 机械革命原生 macOS 硬件控制中心（键盘 / 风扇 / 性能模式 / 电池养护 / 水冷），MechrevoEC.kext 零依赖，macOS 13–26 |
| hackbook | [aalmamunsikder](https://github.com/aalmamunsikder/hackbook) ★29 | GUI 工具：检测硬件、生成 OpenCore 文件、制作 macOS 安装 U 盘；支持 macOS 10.13–26，Linux/Windows/macOS；早期实验性 |
| s0ix-sleep-macos | [Game-5040](https://github.com/Game-5040/s0ix-sleep-macos) | 无 S3 的 AMD Fire Range + NVIDIA Blackwell S0ix/Deep Idle 睡眠方案（SleepHalt.kext + SSDT-LPS0 + s0ix-agent），Tahoe 26.7.3 实测 |
| Isengard LCD | [IgorBressan](https://github.com/IgorBressan/Super-frame-isengard-lcd) | SuperFrame Isengard Magic 水冷 2.1 英寸圆屏控制（GIF / 亮度 / 时钟），替代仅 Windows 的 SmartMonitorX28 |

#### 选购建议

| 需求 | 推荐 |
| --- | --- |
| 完整 iMessage / AirDrop / Handoff / AirPlay | **BCM94360Z4**（PCIe 转 M.2） |
| M.2 插槽直接安装 | **Intel AX200/AX201**（AirportItlwm） |
| 笔记本 M.2 插槽 | **MediaTek MT7921/MT7922** 或 **Intel AX210/AX211** |
| USB 外置（临时） | **Realtek RTL8188E** / **RTL8188CU** |
| 老笔记本 | **Intel 8265/8260**（AirportItlwm） |
| 台式机无 M.2 插槽 | **BCM94360Z4 PCIe 卡** 或 **Intel AX210S PCIe 转接卡** |

| 机型名称         | 发布地址                                                                         | 教程地址                                                                                        | 备注                                                       |
| ---------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| **硬件兼容列表** | [链接](https://github.com/CrazyPegAsus/macOS-Mojave-Compatibility-hardware-list) |                                                                                                 | 感谢: [CrazyPegAsus](https://github.com/CrazyPegAsus)      |
| 黑苹果购买指南   | [链接](https://github.com/khronokernel/Anti-Hackintosh-Buyers-Guide)             |                                                                                                 | Hackintosh Buyers Guide                                    |
| 黑苹果安装学院   | [链接](https://github.com/huangyz0918/Hackintosh-Installer-University)           | [链接](https://github.com/huangyz0918/Hackintosh-Installer-University/blob/master/README-CN.md) | 这个和本 repo 功能类似，既然作者开放了，我们也可以收录补充 |
| 黑苹果互助项目   |                                                                                  |                                                                                                 | 和本 repo 类似                                             |




## 其它机型请提交到[这里](https://github.com/daliansky/Hackintosh)

## 感谢名单

- [Apple](https://www.apple.com/) 的 macOS
- [RehabMan](https://github.com/rehabman)维护的项目：[OS-X-Clover-Laptop-Config](https://github.com/RehabMan/OS-X-Clover-Laptop-Config) [Laptop-DSDT-Patch](https://github.com/RehabMan/Laptop-DSDT-Patch) [OS-X-USB-Inject-All](https://github.com/RehabMan/OS-X-USB-Inject-All)等
- [Acidanthera](https://github.com/acidanthera) 维护的项目：[OpenCorePkg](https://github.com/acidanthera/OpenCorePkg) [lilu](https://github.com/acidanthera/Lilu) [AirportBrcmFixup](https://github.com/acidanthera/AirportBrcmFixup) [WhateverGreen](https://github.com/acidanthera/WhateverGreen) [VirtualSMC](https://github.com/acidanthera/VirtualSMC) [AppleALC](https://github.com/acidanthera/AppleALC) [BrcmPatchRAM](https://github.com/acidanthera/BrcmPatchRAM) [MaciASL](https://github.com/acidanthera/MaciASL) 等
- [headkaze](https://www.insanelymac.com/forum/profile/1364628-headkaze/) 提供的工具：[hackintool](https://github.com/headkaze/Hackintool) [PinConfigurator](https://github.com/headkaze/PinConfigurator) [BrcmPatchRAM](https://www.insanelymac.com/forum/topic/339175-brcmpatchram2-for-1015-catalina-broadcom-bluetooth-firmware-upload/)
- [CloverHackyColor](https://github.com/CloverHackyColor)维护的项目：[CloverBootloader](https://github.com/CloverHackyColor/CloverBootloader) [CloverThemes](https://github.com/CloverHackyColor/CloverThemes)
- [ic005k](https://github.com/ic005k/)维护的项目：[OpenCore Auxiliary Tools OpenCore Configurator OCAT](https://github.com/ic005k/QtOpenCoreConfig)
- 宪武整理的：[P-little](https://github.com/daliansky/P-little) [OC-little](https://github.com/daliansky/OC-little)
- [chris1111](https://github.com/chris1111)维护的项目：[VoodooHDA](https://github.com/chris1111/VoodooHDA-2.9.2-Clover-V15) [Wireless USB Adapter Clover](https://github.com/chris1111/Wireless-USB-Adapter-Clover)
- [zxystd](https://github.com/zxystd)开发的[itlwm](https://github.com/zxystd/itlwm) [IntelBluetoothFirmware](https://github.com/zxystd/IntelBluetoothFirmware)
- [lihaoyun6](https://github.com/lihaoyun6)提供的工具：[CPU-S](https://github.com/lihaoyun6/CPU-S) [macOS-Displays-icon](https://github.com/lihaoyun6/macOS-Displays-icon) [SidecarPatcher](https://github.com/lihaoyun6/SidecarPatcher)
- [xzhih](https://github.com/xzhih)提供的工具：[one-key-hidpi](https://github.com/xzhih/one-key-hidpi)
- [Bat.bat](https://github.com/williambj1)更新维护的[精解 OpenCore](https://blog.daliansky.net/OpenCore-BootLoader.html)
- [athlonreg](https://github.com/athlonreg)更新维护的[OpenCore 0.5+ 部件补丁](https://blog.cloudops.ml/ocbook/) [Common-patches-for-hackintosh](https://github.com/athlonreg/Common-patches-for-hackintosh)
- [stevezhengshiqi](https://github.com/stevezhengshiqi) 更新维护的 [XiaoMi NoteBook Pro Hackintosh](https://github.com/daliansky/XiaoMi-Pro-Hackintosh) 和 [one-key-cpufriend](https://github.com/stevezhengshiqi/one-key-cpufriend)
- [Miracle-Sakuno](https://github.com/Miracle-Sakuno) 整理的各平台配置文件
- [github.com](github.com)
- [码云 gitee.io](gitee.io)
- [扣钉 coding.net](coding.net)

## 参考及引用

- https://deviwiki.com/wiki/Dell
- https://deviwiki.com/wiki/Dell_Wireless_1820A_(DW1820A)
- [Hervé](<[https://osxlatitude.com/profile/4953-herv%C3%A9/](https://osxlatitude.com/profile/4953-hervé/)>) 更新的 Broadcom 4350:https://osxlatitude.com/forums/topic/12169-bcm4350-cards-registry-of-cardslaptops-interop/
- [Hervé](<[https://osxlatitude.com/profile/4953-herv%C3%A9/](https://osxlatitude.com/profile/4953-hervé/)>) 更新的 DW1820A 支持机型列表:https://osxlatitude.com/forums/topic/11322-broadcom-bcm4350-cards-under-high-sierramojave/
- [nickhx](https://osxlatitude.com/profile/129953-nickhx/) 提供的蓝牙驱动：https://osxlatitude.com/forums/topic/11540-dw1820a-for-7490-help/?do=findComment&comment=92833
- [xjn819](https://blog.xjn819.com/)： [使用 OpenCore 引导黑苹果](https://blog.xjn819.com/?p=543) [300 系列主板正确使用 AptioMemoryFix.efi 的姿势(重写版）](https://blog.xjn819.com/?p=317)
- [insanelymac.com](https://www.insanelymac.com/)
- [tonymacx86.com](https://www.tonymacx86.com/)
- [远景论坛](http://bbs.pcbeta.com)
- [applelife.ru](https://applelife.ru/)
- [olarila.com](https://www.olarila.com/)
- [Hackintoshlifeit](https://github.com/Hackintoshlifeit)

## QQ 群列表

553283949 [黑果小兵黑苹果技术群 6](https://qm.qq.com/cgi-bin/qm/qr?k=kr_hZc5pKK4TCDRaFPwRlfAiB4528InP&jump_from=webapi) 2000 人群

630724380 [黑果小兵黑苹果技术群 7](https://qm.qq.com/cgi-bin/qm/qr?k=JyGkfKK7U3Xq3TDtpqKOTq_gW7SBg4Uh&jump_from=webapi) 2000 人群

713810838 [黑果小兵黑苹果技术群 8](https://qm.qq.com/cgi-bin/qm/qr?k=e8E-1Ge2lCoBSTlj8Y4zMxX7l7-V63Iv&jump_from=webapi) 2000 人群

688324116 [一起黑苹果](https://qm.qq.com/cgi-bin/qm/qr?k=Fp4HZ5e8A61oCu0GMS5YUqP6COc43-AO&jump_from=webapi) 2000 人群

331686786 [一起吃苹果](https://qm.qq.com/cgi-bin/qm/qr?k=No8zvDfvDicT-GfSApw1RMBI-3MQ7zM3&jump_from=webapi) 2000 人 群

257995340 [一起啃苹果](https://qm.qq.com/cgi-bin/qm/qr?k=acztqL9efoqAOoptc_3moZ9b3Sgczu9_&jump_from=webapi) 2000 人群 远景报备群

875482673 [黑果小兵黑苹果技术群](https://qm.qq.com/cgi-bin/qm/qr?k=aZNyoRum_er2mruqmnbX_93ncHNgsyak&jump_from=webapi) 2000 人群 已满员

1058822256 [黑果小兵黑苹果技术群 2](https://qm.qq.com/cgi-bin/qm/qr?k=1sIT0BDaejgr9t1Hlw16cMnw_Z96zleV&jump_from=webapi) 2000 人群 已满员

819662911 [黑果小兵黑苹果技术群 3](https://qm.qq.com/cgi-bin/qm/qr?k=aJx9xO7vAmyslCuOdK0bRMmDLpvOCeRw&jump_from=webapi) 2000 人群

954098809 [黑果小兵黑苹果技术群 4](https://qm.qq.com/cgi-bin/qm/qr?k=iu042k0X5snr--dzAxOzcsvD9Zft9yx7&jump_from=webapi) 2000 人群

1161377948 [黑果小兵黑苹果技术群 5](https://qm.qq.com/cgi-bin/qm/qr?k=kBV9vCnz-NqtXXJiwnUhaLyJN1D7G0n6&jump_from=webapi) 2000 人群

701278330 [黑苹果无线网卡交流群](https://qm.qq.com/cgi-bin/qm/qr?k=x57TlUmxz88oXGDWjMOOsWokYi8klE11&jump_from=webapi) 1000 人群 DW1820A 技术支持群

891434070 [Catalina 黑苹果交流群](https://qm.qq.com/cgi-bin/qm/qr?k=TUAxSUUtw_T1N62V0kF1sWvMcDr_eoxc&jump_from=webapi) 2000 人群 远景报备群

939122730 [Catalina 黑苹果交流 II 群](https://qm.qq.com/cgi-bin/qm/qr?k=g_rpf7m0LJllE6WHY9c0gVvCTBm1MtuN&jump_from=webapi) 2000 人群

891677227 [黑果小兵高级群](https://qm.qq.com/cgi-bin/qm/qr?k=xsuIOzF7RXYaRTTbJ5o_UjzohRDUx5UY&jump_from=webapi) 2000 人群

943307869 [黑果小兵高级群 II](https://qm.qq.com/cgi-bin/qm/qr?k=aoSvqrbysdjPo0Wa_XvvPuMG9NMEtOie&jump_from=webapi) 2000 人群

275356796 [morefine 黑苹果交流群](https://qm.qq.com/cgi-bin/qm/qr?k=H7hFwiVkZq71L7se6rz3hE9QcacqL-dV&jump_from=webapi) 500 人群 非专用机型请勿加入

869792897 [minisforum U820黑苹果交流群](https://qm.qq.com/cgi-bin/qm/qr?k=TdIS59sEdBCjbz8NbdrQ2IyPG6bMza3_&jump_from=webapi) 500 人群 非专用机型请勿加入

942112153 [天逸 510s Mini 黑苹果交流群](https://qm.qq.com/cgi-bin/qm/qr?k=N5cjw5ksrnmk-RMQ4fPCOo5D_Dxiu47B&jump_from=webapi) 1000 人群 非专用机型请勿加入

673294583 [小新 Pro 黑苹果技术群](https://qm.qq.com/cgi-bin/qm/qr?k=GgcMJM5-98yB-fc6zyGcTI3OuesrSBRk&jump_from=webapi) 2000 人群 非专用机型请勿加入

946132482 [小新 Pro 黑苹果](https://qm.qq.com/cgi-bin/qm/qr?k=r-m99xC-BPIRdVkEjU6duvqXMJ-1FOwA&jump_from=webapi) 500 人群 非专用机型请勿加入

943181023 [联想小新 Air 黑苹果交流群](https://qm.qq.com/cgi-bin/qm/qr?k=OGO_GSX9ZhtbQ_HNns57Vdxm5pR1wH6V&jump_from=webapi) 500 人群 非专用机型请勿加入

247451054 [小米 PRO 黑苹果高级群](https://qm.qq.com/cgi-bin/qm/qr?k=mnawqS-p0Djpx-B1sgjJPtMfUtVpn-2-&jump_from=webapi) 2000 人群，限小米机型


## Telegram 群

黑果小兵的部落阁 [http://t.me/daliansky](https://t.me/daliansky)
黑果小兵的部落阁 #安装问题讨论 [https://t.me/macos_installer](https://t.me/macos_installer)

其他推荐 :
安装和安装后支持小组 [https://t.me/HackintoshLife_it](https://t.me/HackintoshLife_it)

## 微信扫一扫，订阅/直达【黑果小兵的部落阁】

![WeChat](https://blog.daliansky.net/uploads/WeChatandShop.png)

## 关于打赏

如果您认可我的工作，请通过打赏支持我后续的更新

| paypal                                                                                                                             | 微信                                                                                        | 支付宝                                                                                 |
| ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| [![paypal_daliansky](https://images.daliansky.net/DalianSky/blog/paypal_daliansky.png)](https://www.paypal.me/daliansky) | ![wechatpay_160](https://images.daliansky.net/DalianSky/blog/wechatpay_160.jpg) | ![alipay_160](https://images.daliansky.net/DalianSky/blog/alipay_160.jpg) |

## 项目 Star 数增长趋势

[![Stargazers over time](https://api.star-history.com/svg?repos=daliansky/Hackintosh&type=Date)](https://star-history.com/#daliansky/Hackintosh&Date)

[![img](https://img.shields.io/github/stars/daliansky/Hackintosh.svg?color=ff69b4&label=%E7%82%B9%E8%B5%9E&logoColor=ff69b4&style=social)](https://github.com/daliansky/Hackintosh) [![img](https://img.shields.io/github/followers/daliansky.svg?label=%E7%B2%89%E4%B8%9D&logoColor=success&style=social)](https://github.com/daliansky/Hackintosh) ![img](https://img.shields.io/github/contributors/daliansky/Hackintosh.svg?color=red&label=%E8%B4%A1%E7%8C%AE%E4%BA%BA%E6%95%B0) [![img](https://img.shields.io/github/last-commit/daliansky/Hackintosh.svg?color=orange&label=%E6%9C%80%E8%BF%91%E6%8F%90%E4%BA%A4)](https://github.com/daliansky/Hackintosh)

[![Powered by 100milionseek](https://100milionseek.top/badge.svg)](https://100milionseek.top/)
