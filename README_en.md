## Hackintosh long-term maintenance model EFI and installation tutorial

[![img](https://img.shields.io/github/stars/daliansky/Hackintosh.svg?color=ff69b4&label=%E7%82%B9%E8%B5%9E&logoColor=ff69b4&style=social)](https://github.com/daliansky/Hackintosh) [![img](https://img.shields.io/github/followers/daliansky.svg?label=%E7%B2%89%E4%B8%9D&logoColor=success&style=social)](https://github.com/daliansky/Hackintosh) ![img](https://img.shields.io/github/contributors/daliansky/Hackintosh.svg?color=red&label=%E8%B4%A1%E7%8C%AE%E4%BA%BA%E6%95%B0) [![img](https://img.shields.io/github/last-commit/daliansky/Hackintosh.svg?color=orange&label=%E6%9C%80%E8%BF%91%E6%8F%90%E4%BA%A4)](https://github.com/daliansky/Hackintosh)

## Chinese Version: [Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理](README.md)


## Model discussion: [pcbeta.com](http://bbs.pcbeta.com/viewthread-1795904-1-1.html)

<details>
<summary>Changelog</summary>

Last updated: January 2, 2027

- New laptop models: Dell Latitude 3300, Dell Vostro 16 5630, Lenovo Xiaoxin Pad Pro GT 13 (TB378FC, ARM tablet), etc. — 3 models
- Added links (laptops): Lenovo ideapad 330-15IKB, Lenovo Legion 5 15ARH05 / R7000 2020, ASUS ROG Zephyrus M16 GU603ZM, Razer Blade Stealth 2018
- New driver & tool: ninpia (AMD Phoenix 780M Clean-Room full-stack), pascal-macos (NVIDIA MX250 headless Metal)
- December 1 update
- New laptop models: Acer Chromebook 715, ASUS TUF F15 FX506HC, Lenovo IdeaPad 320 / Yoga Slim 7-13ACN05 / Y7000 2019 / ThinkBook 16p G6 IAX / Xiaoxin 14 IAH8, Mechrevo Xingyao14 255, HONOR MagicBook Pro 14 2025 and 16 more
- Added links (laptops / tablets): Surface Pro 4 (Sequoia + AirportMarvell), Mechrevo S1, Xiaomi Pad 7 uke (UniXNU 16K pages), ASRock B450M Pro4, Gigabyte Z390 Gaming X, Yoga Slim 7x (Dell Latitude 7455 port) and more
- New desktops: ASUS ROG Ally RC71L handheld (Tahoe), Ering G660I ITX i9-12900HK (Sequoia)
- December 31 update
- New laptop model: Lenovo ThinkBook 14+ 2025 Ryzen Edition (21VR / Ryzen 7 H 255 / Radeon 780M / Tahoe 26.7.4 / OC 1.0.8)
- Driver update: RedNavi repository moved to rednavi-devs (RDNA3 RX 7800 XT / 7700 XT / 7600 native display + Vulkan + Metal)
- New driver & tool: hackperfect (terminal diagnostics: scans drivers / USB ports / OC config, fixes hidden USB ports)
<!-- Collapsed log keeps only the last 3 days; full history in Changelog.md below -->
<!-- Entries from Dec 30 and earlier are archived in Changelog.md -->

Full changelog: [Changelog](./Changelog.md)

</details>

## Contents
Laptops
- [Hackintosh long-term maintenance model EFI and installation tutorial](#hackintosh-long-term-maintenance-model-efi-and-installation-tutorial)
- [Chinese Version: Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理](#chinese-version-hackintosh-黑苹果长期维护机型-efi-及安装教程整理)
- [Model discussion: pcbeta.com](#model-discussion-pcbetacom)
- [Contents](#contents)
- [Laptops](#laptops)
  - [Acer](#acer)
  - [ASUS](#asus)
  - [DELL](#dell)
  - [Gigabyte](#gigabyte)
  - [Hasee](#hasee)
  - [HP](#hp)
  - [Huawei](#huawei)
  - [Lenovo](#lenovo)
  - [LG](#lg)
  - [Mechrevo](#mechrevo)
  - [MSI](#msi)
  - [Razer Blade](#razer-blade)
  - [Samsung](#samsung)
  - [Shinelon](#shinelon)
  - [Toshiba](#toshiba)
  - [XiaoMi](#xiaomi)
  - [Intel](#intel)
  - [Other](#other)
    - [NVIDIA models (laptops)](#nvidia-models-laptops)
  - [More laptop models](#more-laptop-models)
  - [Laptop resources](#laptop-resources)
- [ARM / Android Tablet](#arm--android-tablet)
- [ARM Single-Board Machines](#arm-single-board-machines)
- [Desktops](#desktops)
- [AMD Ryzen](#amd-ryzen)
- [Intel CPU series](#intel-cpu-series)
  - [ASRock](#asrock)
  - [ASUS](#asus)
  - [Dell](#dell)
  - [Gigabyte](#gigabyte)
  - [HP](#hp)
  - [Intel](#intel)
  - [Lenovo](#lenovo)
- [Minisforum](#minisforum)
  - [MSI](#msi)
  - [Mini series](#mini-series)
  - [NVIDIA models (desktops)](#nvidia-models-desktops)
  - [Other desktops](#other-desktops)
- [Hardware compatibility list](#hardware-compatibility-list)
  - [Intel 11th-14th gen iGPU \& AMD Radeon driver support](#intel-11th-14th-gen-igpu--amd-radeon-driver-support)
    - [Intel Iris Xe / UHD 770 (11th-14th Gen)](#intel-iris-xe--uhd-77011th-14th-gen)
    - [Intel Core Ultra iGPU (Meteor Lake / Arrow Lake)](#intel-core-ultra-igpu-meteor-lake--arrow-lake)
    - [Intel Arc discrete GPUs (Xe2 / Battlemage)](#intel-arc-discrete-gpus-xe2--battlemage)
    - [AMD Radeon (all supported)](#amd-radeon-all-supported)
  - [NVIDIA (NullMoth driver)](#nvidia-nullmoth-driver)
    - [NVIDIA drivers \& tools](#nvidia-drivers--tools)
  - [Wi-Fi card support list](#wi-fi-card-support-list)
    - [Broadcom](#broadcom)
    - [Intel](#intel)
    - [MediaTek](#mediatek)
    - [Realtek](#realtek)
    - [Atheros / Qualcomm](#atheros--qualcomm)
    - [Other](#other)
    - [Buying advice](#buying-advice)
- [Submit other models here](#submit-other-models-here)
- [Acknowledgements](#acknowledgements)
- [References](#references)
- [QQ groups](#qq-groups)
- [Telegram groups](#telegram-groups)
- [Scan the WeChat QR code to follow daliansky's blog](#scan-the-wechat-qr-code-to-follow-dalianskys-blog)
- [Donate](#donate)
- [Star growth](#star-growth)

## Laptops

### Acer

| Model                    | Repository                                                     | Guide                                                     | Notes                                             |
| --------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------ |
| Acer A315-53G               | [Link](https://github.com/hanngoc1406/ACER-A315-53G-Hackintosh-Opencore) |                                                              |                                                  |
| Acer Nitro 5 AN515-46 | [Link](https://github.com/2539421072/AN515-46-macOS-Sequoia-Guide) | | Acer Nitro Dragon 2022 / MT7922 / Sequoia |
| Acer Aspire 5741G | [Link](https://github.com/AlexHackintosh/Acer-Aspire-5741G-High-Sierra) | | |
| Acer Aspire VX5-591G | [Link](https://github.com/cleyton1986/Hackintosh-VX5-591G) |  | OpenCore | NVIDIA GTX 1050 |
| Acer Aspire 3 | [Link](https://github.com/Sulaiman3352/Hackintosh_acer3) |  |  |
| Acer aspire v3 | [Link](https://github.com/ValeriiCreates/EFI-for-acer-aspire-v3-772) |  |  |
| Acer Aspire 3 A315-51       | [Link](https://github.com/ZeroInfinityXDA/Acer-A315-51-Hackintosh) |                                                              |                                                  |
| Acer Aspire 3 A315-54K-34P6 | [Link](https://github.com/velickovicdj/A315-54K-34P6_OpenCore_Big_Sur) |                                                              |                                                  |
| Acer Aspire 3 A315-56 | [Link](https://github.com/NaseelNiyas/Acer-a315-56-Opencore) | | |
| Acer Aspire A514-51G        | [Link](https://github.com/yosisetiawan/EFI-Hackintosh-Acer-A514-51G) |                                                              |                                                  |
| Acer Aspire A514-52-37H1    | [Link](https://github.com/samleong123/Acer-Aspire-A514-52-37H1-macOS-Catalina-Clover-EFI) |                                                              |                                                  |
| Acer Aspire A515-51G        | [Link](https://github.com/h-okon/Acer-Aspire-A515-Hackintosh) [Link](https://github.com/AnshulRaghav/Acer-Big-Sur-Hackintosh) |                                                              |                                                  |
| Acer Aspire A515-51G        | [Link](https://github.com/Siddhesh1197/Acer-A515-51G-Hackintosh) | [Link](https://github.com/Siddhesh1197/Acer-A515-51G-Hackintosh/blob/master/README.md) |                                                  |
| Acer Aspire A515-53G-5269 | [Link](https://github.com/TristanListanco/Acer-A515-53G-5269-Opencore-EFI)  |  | |
| Acer Aspire A515-55 | [Link](https://github.com/hanlywijaya/Acer-Aspire-A515-55-Opencore) |  | |
| Acer A515-51G-58VH          |                                                              |                                                              |                                                  |
| Acer A515-52G-58LZ | [Link](https://github.com/tucano3000/ACER-A515-52G-58LZ-HACKINTOSH-OPENCORE) | | |
| Acer A715                   | [Link](https://github.com/WangGang-a1/Acer-A715-EFI)         |                                                              |                                                  |
| Acer Aspire 7 Gaming | [Link](https://github.com/long5436/Ryzentosh-Acer-aspire-7-A715-42G-Opencore-EFI) | | AMD Ryzen 5 5500U |
| Acer Aspire 7 A715-75G-50SA | [Link](https://github.com/AbhaySingh15/Acer-aspire-7-A715-75G-Opencore-EFI) | | |
| Acer Aspire 7 A715-75G-50TA | [Link](https://github.com/ambujs89/acer-aspire-7-A715-75G-50TA-Opencore-EFI)                                                                                                                                     |                                                                                      |                                            |
| Acer Aspire E1-471G         | [Link](https://github.com/matthew728960/Clover-ACER-E1-471G) | [Link](https://github.com/matthew728960/Clover-ACER-E1-471G/blob/master/README.md) | ACER Aspire E1-471g                              |
| Acer Aspire E5-471G         | [Link](https://github.com/THLIVSQAZ/ACER-E5-471G-OpenCore) [Link](https://github.com/THLIVSQAZ/ACER-E5-471G-Clover) |                                                              |                                                  |
| Acer Aspire E5 475G         | [Link](https://github.com/hilmanshini/Acer-Aspire-E5-475G-Clover-Hackintosh) |                                                              |                                                  |
| Acer Aspire E5-476G         | [Link](https://github.com/budhilaw/Acer-E5-476G-Hackintosh) [Link](https://github.com/rockavoldy/Acer-E5-476G-Hackintosh)<br />[Link](https://github.com/temamumtaza/Hackintosh-Catalina-Acer-e5-476g) |                                                              | Link 1 = i5-8250U; Link 2 = i3-6006U (OpenCore) |
| Acer Aspire E5-571-5552     | [Link](https://github.com/GaryDoooo/acer_e51_osx)            |                                                              |                                                  |
| Acer Aspire E5-571G         | [Link](https://github.com/daviiid99/Acer-Aspire-E5-571G)     |                                                              |                                                  |
| Acer Aspire E1-571G         | [Link](https://github.com/DiogoSilva48/Acer-E1-571G-Hackintosh) |                                                              |                                                  |
| Acer Aspire E1-572G         | [Link](https://github.com/TonyStark10006/Acer_E1-572G_Hackintosh_EFI) |                                                              |                                                  |
| Acer Aspire E5-575G         | [Link](https://github.com/Davone98/Hackintosh-Acer-Aspire-E5-575G) |                                                              |                                                  |
| Acer Aspire E5-575G-53vg    | [Link](https://github.com/RabinPhaiju/acer-aspire-e5-575g-53vg-EFI)                                                                                                                                              |                                                                                      |                                            |
| Acer Aspire E5-575 | [Link](https://github.com/nishansalian/acer-aspire-e5-575-hackintosh-efi) | | i3-6100U / Skylake / Monterey ~ Tahoe / replace Wi-Fi card |
| Acer Aspire P3-171 | [Link](https://github.com/youheng7185/aspire-p3-171-opencore-efi) | | |
| Acer Aspire V 15 V5-591G    | [Link](https://github.com/kushwavez/acer-aspire-v5-591g-clover-efi) |                                                              |                                                  |
| Acer Aspire V3-371 | [Link](https://github.com/WhosPix3l/Aspire-V3-EFI) | | |
| Acer Aspire VN7-591G        | [Link](https://github.com/zhangyan56/acer-vn7-591G-i5-4210H-macos-10.15.5-EFI) |                                                              |                                                  |
| Acer ES1-572-37pz           | [Link](https://github.com/joodrew/hackintosh-acer-es1-572-37pz) |                                                              |                                                  |
| Acer F5-573G                |                                                              |                                                              |                                                  |
| Acer F5-573G-55PJ           |                                                              |                                                              |                                                  |
| Acer F5-573g-75A3           | [Link](https://github.com/vinicioslc/HACKINTOSH-ACER-F5-573G-75A3) |                                                              |                                                  |
| Acer Nitro 5 AN515-44-R99Q | [Link](https://github.com/myusernameisvista/Acer-Nitro-5-AN515-44-Ryzentosh-EFI) | | AMD Ryzen 5 4600H |
| Acer Nitro V15 (RTX 4050) | [Link](https://github.com/ravaloot/Acer-Nitro-V15-Hackintosh) [Link](https://github.com/sasiskax41/nitro-v15-rtx4050-hackintosh) | | RTX 4050 + NullMoth 2.5.4 Metal / AMD Ryzen |
| Acer Nitro V15 ANV15-41-R2M0 | [Link](https://github.com/nftcworks/Acer-Nitro-V15-Ryzen-7535HS-Radeon660M) | | Ryzen 5 7535HS / Radeon 660M Metal 3 (Radeonized 0.1.1) / RTX 2050 off by default via SSDT-dGPU-Off (optional NullMoth 2.8.1 + PrimeBridge 0.7.1 Metal 4) / MT7921 / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,2 |
| Acer Nitro 5 AN515-50U2     | [Link](https://github.com/Lojhan/EFI-ASPIRE-5-NITRO-AN515-50U2) |                                                              |                                                  |
| Acer Nitro 5 AN515-52       | [Link](https://github.com/tien191web/Acer-Nitro5-AN515-52-EFIhackintosh) |                                                              |                                                  |
| Acer Nitro 5 AN515-52-593F | [Link](https://github.com/ezyway/EFI-AN515-52-593F) | | |
| Acer Nitro 5 AN515-54       | [Link](https://github.com/jigarpatel7600/Acer-Nitro5)        |                                                              |                                                  |
| Acer Nitro 5 AN515-54-51NJ | [Link](https://github.com/MKC-MKC/Acer_Nitro_5_AN515-54-51NJ-EFI-OpenCore) | | |
| Acer Nitro 5-an515-54-58CL  | [Link](https://github.com/YuryRegis/Acer-Nitro5-AN515-54-58CL) |                                                              |                                                  |
| Acer Nitro 5 AN515-56 | [Link](https://github.com/Kleo08s/AN515-56-OC) | | i7-11370H / Iris Xe + GTX 1650 Mobile (dGPU untested) / 16GB / 15.6" FHD 144Hz / OC 0.8.7 / Tahoe 26.7 |
| Acer Nitro 5 AN515-57 | [Link](https://github.com/doctor0403/hackintosh-acer-nitro-an515-57-opencore) | | i7-11800H (Tiger Lake-H45) / UHD 0x9A60 via WhateverXe 0.8.7 (-wegnoegpu -wex-skip-gputicks -wex-tgl-edp-keep) / RTX 3050 Ti 10DE:25A0 disabled / Killer AX1650i via ForbiddenItlwm / ALC295 layout 13 / USBToolBox UTBMap / OC / Tahoe 26 (25G429) / MacBookPro16,2 |
| Acer nitro 5 an517-51       | [Link](https://github.com/SaeedHaidar/Nitro-5-an517-51-Hackintosh) |                                                              |                                                  |
| Acer Nitro 5 an517-51-55NT | [Link](https://github.com/sostenesg7/Nitro5-an517-51-55NT-hackintosh-EFI) | | |
| Acer Predator Helios 300    | [Link](https://github.com/PruvostMaxime/Hackintosh-Predator-300) [Link](https://github.com/KadeReolance/Predator-Helios-300-OpenCore-0.6.2)<br />[Link](https://github.com/suryavamsi6/EFI_Acer_Predator_Helios_300) |                                                              |                                                  |
| Acer Predator G3-571        | [Link](https://github.com/geminis3/Predator-G3-571-OC)       |                                                              |                                                  |
| Acer Predator Triton 500 (PT515-51) | [Link](https://github.com/rojandotpro/PT515-51-Hackintosh) | | Tahoe + custom PredatorSense app |
| Acer Swift 3                | [Link](https://github.com/FallenChromium/Acer-Swift3-2018-hackintosh) |                                                              | SF315-51-518S                                    |
| Acer Swift 3 52G            | [Link](https://github.com/geekcjj/Clover-Acer-Swift3-SF315-52G) |                                                              | Acer-Swift3-SF315-52G                            |
| Acer Swift 3 SF314-54       | [Link](https://github.com/diepeterpan/Acer-Swift-3-SF314-54-2018-MacOS-Big-Sur) |                                                              |                                                  |
| Acer Swift 3 SF314-56 | [Link](https://github.com/mahmutburaktansu/Acer-Swift-3-SF314-56-Hackintosh-EFI) | | Sequoia 15.8.1 / OC 1.0.8 / MacBookPro15,2 |
| Acer Aspire E5-523 | [Link](https://github.com/Lost-Entrepreneur439/aspire-e5-523-hackintosh) | | Ventura 13 / OC / MacBookPro14,1 |
| Acer Swift 3 SF314-55G      | [Link](https://github.com/cjtim/SF314-55G-hackintosh) [Link](https://github.com/cjtim/SF314-55G-hackintosh) |                                                              | Acer Swift 3 2019 SF314-55G                      |
| Acer Swift 5                | [Link](https://github.com/ghayyem/acer_swift_5_1065g7)       |                                                              | i7-1065G7                                        |
| Acer Veriton D430 Gen4/6    | [Link](https://github.com/SummerEmber/ACER-Veriton-D430-Gen4) [Link](https://github.com/SummerEmber/ACER-Veriton-D430-Gen6) |                                                              |                                                  |
| Acer V3-471G                | [Link](https://github.com/oneveb/Acer-V3-471G)               |                                                              |                                                  |
| Acer V3-572G-51MR           | [Link](https://github.com/AnoldmanLiSir/Acer-V3-572G-51MR)   | [Link](https://github.com/AnoldmanLiSir/Acer-V3-572G-51MR/blob/master/README.md) |                                                  |
| Acer V5-572                 | [Link](https://github.com/7ack/Acer-V5-572-Hackintosh)       | [Link](https://github.com/7ack/Acer-V5-572-Hackintosh/blob/master/readme.md) |                                                  |
| Acer Aspire V5-573P         | [Link](https://github.com/xtrs84zk/Aspire-V5-573P-Hackintosh) |                                                              |                                                  |
| Acer VN7-793g               | [Link](https://github.com/cedric-bour/Acer-VN7-793g-Hackintosh) |                                                              |                                                  |
| Acer-K50-10-525V            | [Link](https://github.com/mingslife/Acer-K50-10-525V-Hackintosh) |                                                              |                                                  |
| Acer VX5-591G           | [Link](https://github.com/Chakid/Acer-VX15-Hackintosh)       |                                                              |            AcerNitro3                |
| Acer TravelMate P246-MG | [Link](https://github.com/sebasrock156/Acer-TravelMate-P246-MG-OpenCore) | | |
| Acer Travelmate P248     | [Link](https://github.com/jamesciq/Acer-Travelmate-P248-hackintosh-EFI) |                                                           |                             |
| Acer TravelMate TX520-G2-MG | [Link](https://github.com/zqlovezone/ACER-TX520-Hackintosh-Opencore) |                                                              |                                                  |
| Acer P258-MG                | [Link](https://github.com/lgs3137/ACER_P258_MG-macOS)        |                                                              |    |
| Acer A315-55G	|[Link](https://github.com/tkkinn/opencore-a315-55g)	|		|		|
| Acer Aspire VX15	|[Link](https://github.com/dongcodebmt/VX5-591G-OpenCore)	|		|		|
| Acer Swift 5 SF514-53T | [Link](https://github.com/loktoto/Acer-Mac-EFI) |  | i7-8565U / UHD 620 / AC 9560 / Sequoia 15.8.3 / OC 1.0.9 |
| Acer Chromebook 715 (CB715-1W) | [Link](https://github.com/tankoki/Acer-Chromebook715-Hackintosh) | | i5-8250U / UHD 620 / MrChromebox coreboot / KblAVSAudio / Sequoia 15.8.5 |
| Acer Aspire Lite AL15-41 | [Link](https://github.com/777abhishek/acer-al15-41-hackintosh) | | Ryzen 7 5700U / Radeon / NootedRed 0.9.0 / RTL8851BE / Tahoe 26.7.5 (sleep and iMessage unreliable) |
| Acer Aspire 8730G (2008) | [Link](https://github.com/SlightlySuperior94/Acer-Aspire-8730G-Legacy-Hackintosh) | | 18.4" 2008 old platform / OpenCore + custom drivers Legacy Hackintosh |
| Acer Aspire 5920G (2007) | [Link](https://github.com/SlightlySuperior94/Acer-Aspire-5920G-Legacy-Hackintosh) | | 2007 old platform / Mac OS X 10.4 Tiger → macOS 26 Tahoe |
| Acer Nitro V15 ANV15-51 | [Link](https://github.com/LucasRibeiro36/acer-nitro-anv15-51-hackintosh) | | Intel UHD (WhateverXe) + RTX 3050 (nullmoth 3.4.1) hybrid / Sequoia 15.8.4 / custom kext |
| Hackintosh | [Link](https://github.com/daliansky/Hackintosh) |  |  |

### ASUS

| Model                          | Repository                                                     | Guide                                                     | Notes                                                         |
| --------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| ASRock B560M | [Link](https://github.com/QuanTrieuPCYT/ASRock-B560M-Pro4_Hackintosh) |  | OpenCore | i9-11900F | AMD Radeon RX 6600 |
| Asus A43SJ                        | [Link](https://github.com/badruzeus/Hackintosh-Asus-A43SJ)   | [Link](https://github.com/badruzeus/Hackintosh-Asus-A43SJ/blob/master/README.md) | Asus A43SJ                                                   |
| Asus A411UF                       | [Link](https://github.com/faizauthar12/Asus_A411UF_Hackintosh) |                                                              |                                                              |
| Asus A441-A456 | [Link](https://github.com/DanteHub/hackintool-oc-ASUAA441-A456) | | |
| Asus A442UF                       | [Link](https://github.com/ryansat/Hackintosh-A442UF)         |                                                              |                                                              |
| Asus A442URR                      |                                                              |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Asus A455LA                       | [Link](https://github.com/Semutbanyak/Semutbanyak-Asus-A455LA-WX668D-hackintosh-OpenCore) |                                                              | Asus S455LA                                                  |
| Asus A455LF-WX039D Series         | [Link](https://github.com/asepms92/Hackintosh-Asus-A455LF-Notebook) |                                                              |                                                              |
| Asus A456UF (X456UF)               |                                                              |                                                              |                                                              |
| Asus A550JK4200                   | [Link](https://github.com/hehuapei/ASUS-a550jk-4200---macOS) |                                                              |                                                              |
| Asus F455LD                       | [Link](https://github.com/athlonreg/Asus-F455LD-i5-4210u)    |                                                              |                                                              |
| Asus FL5900U                      | [Link](https://github.com/rjm521/asus-fl5900u-hackintosh-oc) |                                                              |                                                              |
| Asus FX55VD DM001D | [Link](https://github.com/fikriardyant/ASUS-fx553vd-dm001d-hackintosh-OC) | | |
| Asus FX504GE-ES72                 | [Link](https://github.com/MegaStood/Hackintosh-FX504GE-ES72) |                                                              |                                                              |
| Asus FX505GD                      | [Link](https://github.com/kreactnative/hackintosh-mojave-fx505gd) |                                                              | ASUS TUF GAMING FX505GD-BQ071T                               |
| Asus FX505GT | [Link](https://github.com/XIONGBAB/ASUS_FX505_EFI) | |  |
| Asus F556U (X556UQK)              | [Link](https://github.com/systemfaliure/Asus-X556UQK-hackintosh#Asus-f556u-x556uqk---high-sierra-hackintosh) | [Link](https://github.com/systemfaliure/Asus-X556UQK-hackintosh/blob/master/README.md) | Asus F556U (X556UQK)                                         |
| Asus FX50J                        | [Link](https://github.com/Xc2333/Hackintosh-Asus-FX50J)      |                                                              |                                                              |
| Asus FX50V                        | [Link](https://github.com/Cyberhan123/Hackintosh-ASUS--FX50V) |                                                              |                                                              |
| Asus FX86FE (FX505GE)                 | [Link](https://github.com/EricCui2333/FX86FE-OpenCore-0.5.5) |                                                              |                                                              |
| Asus FX533VD                      |                                                              |                                                              |                                                              |
| Asus GL503GE                      | [Link](https://github.com/Bimoaryo5/ASUS-GL503GE-Hackintosh-master) |                                                              |                                                              |
| Asus FX86FE (TUF Gaming 6)         | [Link](https://github.com/MEMUZE-Hackintosh/ASUS-FX86FE-OC) [Link](https://github.com/1260839205/FX86FE-OC-EFI) |                                                              |                                                              |
| Asus GL551JW                      | [Link](https://github.com/zacharyrs/GL551JW-Hackintosh)      |                                                              |                                                              |
| Asus GL552VW                      | [Link](https://github.com/originman521/Hackintosh-ASUS-FXPRO-GL552VW) [Link](https://github.com/Armageddon95/ASUS-GL552VW-OC-EFI) |                                                              | TUF Gaming 2016 FXPRO                                          |
| Asus G60VW                        |                                                              |                                                              |                                                              |
| Asus K501LB                       | [Link](https://github.com/ApolloRisky/EFI_Clover-Asus-K501LB-Mojave) |                                                              |                                                              |
| Asus K550J | [Link](https://github.com/BrandTime/Asus-K550J-Hackintosh) | | |
| Asus K555UB Series                | [Link](https://github.com/sutsurup/ASUS-K555UB-Hackintosh)   | [Link](https://github.com/sutsurup/ASUS-K555UB-Hackintosh/blob/master/README.md) | XO092T - XO093T - XO096T - XO097T<br />XO066T - XO198T - XO266T - XO099D - XO227D |
| Asus K55VD                        | [Link](https://github.com/southernvevo/Asus-K55VD-HACKINTOSH) | [Link](https://github.com/southernvevo/Asus-K55VD-HACKINTOSH/blob/master/README.md) | Asus K55VD                                                   |
| Asus K555LD                       | [Link](https://github.com/kongbg/asus-k555ld-4210U)          | [Link](https://github.com/kongbg/asus-k555ld-4210U/blob/master/README.md) | Asus K555LD                                                  |
| Asus VivoBook M413IA | [Link](https://github.com/AppleOSX/M413IA) |  | R5-4500U |
| Asus VivoBook FL8700JP (X509JP) | [Link](https://github.com/bilijp153/ASUS-VivoBook-FL8700JP-X509JP--icelake-i7-1065G7-Hackintosh) | | i7-1065G7 / Ice Lake |
| Asus N550JK                       | [Link](https://github.com/AlirezaTheH/asus-n550jk-hackintosh) |                                                              |                                                              |
| Asus N550JV                       | [Link](https://github.com/bakedpotato191/asusn550jv-hackintosh) |                                                              |                                                              |
| Asus N551JK                       | [Link](https://github.com/basett1/Asus-N551JK-OC-EFI)        |                                                              |                                                              |
| Asus Laptop N56VZ                 | [Link](https://github.com/signxer/N56VZ-Hackintosh)          |                                                              |                                                              |
| Asus P8P67 PRO                    | [Link](https://github.com/rafaelmaeuer/Asus-P8P67Pro-Hackintosh) | [Link](https://github.com/rafaelmaeuer/Asus-P8P67Pro-Hackintosh/blob/master/readme.md) |                                                              |
| Asus R414U                        |                                                              | [Link](https://github.com/LHB6540/Asus-R414-Hackintosh-10.15.4) | 10.13&10.15                                                  |
| Asus ROG GL502VSK                 | [Link](https://github.com/bursonz/ASUS-ROG-Strix-S5-GL502VSK-Hackintosh) |                                                              |                                                              |
| Asus ROG Strix G15 G512LU         | [Link](https://github.com/MahdiBM/OpenCoreHackintoshEFI)     |                                                              |                                                              |
| Asus ROG Strix G15 - G512LV       | [Link](https://github.com/ehinium/Asus-ROG-Strix-G15-G512LV-OpenCore) |                                                              | i7 10750H                                                    |
| Asus ROG GL552JX                  | [Link](https://github.com/javanesse/Asus-ROG-GL552JX-High-Sierra-10.13-Hackintosh) |                                                              | Asus ROG GL552JX                                             |
| Asus ROG GL552VX                  | [Link](https://github.com/xuanquydsr/Gl552VX-Mojave) [Link](https://github.com/ifuncoding/EFI-OC-ROG-gl552vx) |                                                              |                                                              |
| Asus ROG GL553VD                  | [Link](https://github.com/MohammadtaghiFarkhondekar/macOS-Mojave-For-Asus-ROG-GL553VD) |                                                              |                                                              |
| Asus ROG Strix Hero II GL504GM    | [Link](https://github.com/664235822/EFI-OpenCore)            |                                                              | ASUS ROG Strix G (2020)                                      |
| Asus ROG X13 Flow | [Link](https://github.com/zabdottler/ROG-X13-Flow-hackintosh) | | ASUS Zephyrus G13 AMD Ryzen 9 5900HS |
| Asus ROG Zephyrus M GM501GS       | [Link](https://github.com/kylergib/Asus-Zephyrus-M-gm501gs-Mojave) |                                                              |                                                              |
| Asus ROG Zephyrus M15 GU502LW     | [Link](https://github.com/RmondJone/ROG-Zephyrus-M15-Hackintosh-GU502LW) |                                                              | ASUS ROG Zephyrus M15                                             |
| Asus ROG Zephyrus S GX531GS       |                                                              |                                                              | ASUS ROG Zephyrus Duo 3                                           |
| Asus ROG-Zephyrus-G14-GA401 (2020-2021) | [Link](https://github.com/PIut02/ROG-Zephyrus-G14-GA401-Hackintosh) | | ASUS Zephyrus G14<br />AMD Ryzen 7 4800HS/5800HS |
| Asus ROG Zephyrus G14 2022 (GA402RJ) | [Link](https://github.com/ttpro7/ZephyrusG14-2022-Hackintosh) | | i7-12700H + RTX 3060 / Tahoe 26.7.1 / Parallels |
| Asus ROG Zephyrus G14 2021 (GA401QM) | [Link](https://github.com/abelendeshaw/Hackintosh-EFI) | | Ryzen 7 5800HS + RTX 3060 / Tahoe troubleshooting guide |
| ASUS ROG Strix G713PV | [Link](https://github.com/Tao0803nji/Asus-ROG-Strix-G713PV-Hackintosh) | | Ryzen 9 7845HX + RTX 4060 / macOS 26 |
| Asus ZenBook 13 OLED UX325EA | [Link](https://github.com/AS2812/ZenBook-UX325EA-Hackintosh) | | i7-1165G7 / Sonoma + WhateverXe fixing the black screen |
| Asus ROG GL703ge                  |                                                              |                                                              |                                                              |
| ASUS ROG GL753VD | [Link](https://github.com/namxg6626/Asus-GL753VD-hackintosh-opencore) | | |
| Asus ROG Strix G17 G712LW | [Link](https://github.com/tueminh192/Asus-g712lw-prebuilt-efi) | | |
| Asus ROG GX701                    | [Link](https://github.com/laeo/hackintosh-rog-gx701-efi)     |                                                              |                                                              |
| Asus S4000VA                      | [Link](https://github.com/stonexing/Asus-S4000VA8550-Hackintosh) |                                                              | ASUSZenBook i7-8550U                                            |
| Asus S4100V                       | [Link](https://github.com/loong1992/Asus_S4100VN8250U_Hackintosh) |                                                              |                                                              |
| Asus S510UQ                       | [Link](https://github.com/KINGKONG2808/Hackintosh_ASUSS510UQ) [Link](https://github.com/JoK3rLeE/Asus-S510UQ-BQ178T) |                                                              | Asus VivoBook S150UQ-BQ178T                                  |
| Asus S5300FN                      | [Link](https://github.com/Jie2GG/Hackintosh-ASUS-S5300FN)    |                                                              | ASUS ZenBook 2nd gen                                                |
| Asus S530UN                       | [Link](https://github.com/tunglamvghy/AsusS530UN-hackintosh) |                                                              |                                                              |
| Asus TP300LD                      | [Link](https://github.com/danang-id/ASUS-TP300LD-ESP)        |                                                              |                                                              |
| Asus TP412FA | [Link](https://github.com/danang-id/ASUS-TP412FA-ESP) | | |
| Asus TUF Gaming FX504             | [Link](https://github.com/PoomSmart/Asus-FX504GE-Hackintosh) [Link](https://github.com/angeljavan/AUSU-FX80GE-FX504Ge-efi) | [Link](https://github.com/PoomSmart/Asus-FX504GE-Hackintosh/blob/master/README.md) | ASUS FX80GE FX504GE                                          |
| Asus TUF FX504 (GE/GD/GM) | [Link](https://github.com/aelbassuony/ASUS-TUF-FX504-Hackintosh) | | i7-8750H / UHD 630 / macOS Tahoe / OC 1.0.8 |
| Asus ROG Flow X13 (2023) | [Link](https://github.com/DrLinjiu/ROG-Flow-X13-2023-Hackintosh) | | AMD Ryzen / macOS Sequoia+Tahoe / dual-mode touch / manual OCAT tuning |
| Asus TUF 505GE                    | [Link](https://github.com/SonHai32/TUF_505GE_EFI_OC_0.6.6_SP_BigSur) |                                                              |                                                              |
| Asus TUF 15 FX506L                | [Link](https://github.com/VGerris/asus-tuf-15-opencore)      |                                                              |                                                              |
| Asus TUF F15 (FX506LHB) | [Link](https://github.com/burakceyy/ASUS-TUF-F15-FX506LHB-macOS-Tahoe-EFI) | | i5-10300H / UHD 630 / AX210 / macOS Tahoe |
| Asus TUF F15 (FX507ZC4) | [Link](https://github.com/Anakagung24/efi-hackintosh-asus-tuf-f15-fx507zc4) [Link](https://github.com/rty-ann/asusfx507zc4hackintosh) | | i7-12700H / WhateverXe Metal 2 / Sequoia / OC 1.0.9<br />rty-ann build: Sequoia 15.8.3 / OC 1.0.8 DEBUG / Iris Xe 80EU @144Hz Metal 2 |
| Asus UX32VD | [Link](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh) | | |
| Asus UX461UA                      | [Link](https://github.com/UdaraWanasinghe/Asus-UX461UA-OpenCore-EFI) |                                                              |                                                              |
| Asus UX501JW                      | [Link](https://github.com/firefly917/Hackintosh_Asus-UX501JW_Mojave) |                                                              |                                                              |
| Asus VivoBook 15 X510UQ / S5100UQ | [Link](https://github.com/wishayne/hackintosh-Asus-S5100UQ-X510UQ) |                                                              |                                                              |
| Asus Vivobook S13 S330FN          | [Link](https://github.com/deniro98/s330fn)                   |                                                              |                                                              |
| Asus X441U                        | [Link](https://github.com/Bach0409/EFI-Asusx441u)            |                                                              | ASUS adol I330FN                                             |
| Asus X441UA-GA348T | [Link](https://github.com/nu99etz/ASUS-X441UA-GA348T-Hackintosh-EFI-OpenCore) | |  |
| Asus X441UB                       |                                                              |                                                              |                                                              |
| Asus X411UF | [Link](https://github.com/itsluquis/ASUS-S14-X411-OpenCore) | | |
| Asus X441UV                       | [Link](https://github.com/MinorityCode/asus-x441uv-hackintosh-files) |                                                              |                                                              |
| Asus VivoBook A412F | [Link](https://github.com/lay870/EFI-OC-Monterey-ASUS-VivoBook-A412F) [Link](https://github.com/Galaxon2710/ASUS-VivoBook-A412FA-Hackintosh-Sonoma) | | |
| Asus A442URR                      |                                                              |                                                              |                                                              |
| Asus VivoBook FL8000u             | [Link](https://github.com/jacid233/hackintosh-for-fl8000u)   |                                                              |                                                              |
| Asus VivoBook FL8000UQ            | [Link](https://github.com/alexanderkin/ASUS-FL8000UQ-Hackintosh/releases) | [Link](https://github.com/alexanderkin/ASUS-FL8000UQ-Hackintosh) | ASUS FL8000UQ i7-8550U GeForce 940MX                         |
| ASUS VivoBook FL8700JP            | [Link](https://github.com/bilijp153/ASUS-VivoBook-FL8700JP-Hackintosh) |                                                              |                                                              |
| Asus VivoBook Max X441UVK         | [Link](https://alfinauzikri.github.io/Asus-Vivobook-Max-X441UVK-Hackintosh/) |                                                              |                                                              |
| Asus VivoBook K15 OLED (K513EA) | [Link](https://github.com/Kaushal-snap/ASUS-VivoBook-K15-OLED-Hackintosh) | | i5-1135G7 / Iris Xe / Tahoe 26.7.1 |
| ASUS Vivobook S15 S5507QA (Snapdragon) | [Link](https://github.com/adamikoo/snapdragon-hackintosh-asus-vm) | | Snapdragon ARM64 / QEMU dual-boot experiment |
| ASUS Vivobook Pro 15 N580GD | [Link](https://github.com/Iwantwater1116/EFI_Hackintosh_ASUS_VivoBook_Pro_15_N580GD_OC7.3) | | |
| ASUS VivoBook Max X441U (X441UA/UV/UR) | [Link](https://github.com/imam-muwatok/opencore-asus-x441u-started) | | i3-6006U / HD 520 / 920MX disabled / macOS (OpenCore) |
| Asus VivoBook S15 S510UA          | [Link](https://github.com/tctien342/Asus-Vivobook-S510UA-High-Sierra-10.13-Hackintosh) | [Link](https://github.com/tctien342/Asus-Vivobook-S510UA-High-Sierra-10.13-Hackintosh/blob/master/README.md) | Vivobook S510UA                                              |
| Asus Vivobook S530UA BQ100T       | [Link](https://github.com/superzeldalink/Asus-Vivobook-S530-hackintosh) |                                                              |                                                              |
| Asus Vivobook S510UNR - BQ114     | [Link](https://github.com/dayfly/Asus-S510UN-EFI)            |                                                              |                                                              |
| Asus VivoBook S510UQ-BQ178T       | [Link](https://github.com/JoK3rLeE/Asus-S510UQ-BQ178T)       |                                                              |                                                              |
| Asus VivoBook X510UQR             | [Link](https://github.com/nguyentrucxinh/Asus-VivoBook-X510UQR-Hackintosh) | [Link](https://github.com/nguyentrucxinh/Asus-VivoBook-X510UQR-Hackintosh/blob/master/README.md) |                                                              |
| Asus VivoBook X509FA              | [Link](https://github.com/chuquoctuan2704/Asus_vivobook_X509FA_EFI_OC) |                                                              |                                                              |
| Asus VivoBook X509FB              | [Link](https://github.com/Miracle-Sakuno/Asus-VivoBook-X509FB-Hackintosh) |                                                              |                                                              |
| Asus Vivobook X515JA | [Link](https://github.com/Bhavinjain260/Asus-Vivobook15-X515JA-Opencore) | | |
| Asus VivoBook Y5000U (X507UBR)    | [Link](https://github.com/lgs3137/ASUS_Y5000U_X507UBR-macOS) |                                                              |                                                              |
| Asus W419LD                       | [Link](https://github.com/Yasin27878/Hackintosh-ASUS-W419LD) |                                                              |                                                              |
| Asus X45C                         | [Link](https://github.com/ipang-dwi/efi-high-sierra)         |                                                              |                                                              |
| Asus X450JB                       | [Link](https://github.com/xiaoMGitHub/Asus_X450JB_Hackintosh) |                                                              |                                                              |
| Asus X455LA                       | [Link](https://github.com/FajarBaiz/X455LA-EFI-HACKINTOSH)   |                                                              |                                                              |
| Asus X455LJ                       | [Link](https://github.com/umarhadi/asus-x455lj-mojave)       |                                                              |                                                              |
| Asus X540LJ                       | [Link](https://github.com/shammu2bd/Asus-X540LJ-Hackintosh-OpenCore) |                                                              |                                                              |
| Asus X542u                        | [Link](https://github.com/nguyencuongit96/efi-asus-x542-hackintosh) |                                                              |                                                              |
| Asus X542UN                       | [Link](https://github.com/yCatDev/asus_x542un-hackintosh)    |                                                              |                                                              |
| Asus X550JX                       | [Link](https://github.com/gaoliang/Asus-X550JX-Hackintosh)   |                                                              |                                                              |
| Asus X550VQ                      | [Link](https://github.com/engsr6982/ASUS-X550VQ-Hackintosh) |                                                              |                                                              |
| Asus X550VX                       | [Link](https://github.com/lramadhan/hackintosh-asus-x550vx)  |                                                              |                                                              |
| Asus X550VXK                      | [Link](https://github.com/Giovix92/efi_x550vxk)              |                                                              |                                                              |
| Asus X555LB                       | [Link](https://github.com/emre1393/Asus-x555lb-mojave-efi)   |                                                              |                                                              |
| Asus X555UA                       | [Link](https://github.com/trinhdvt/OpenCore-EFI)             |                                                              |                                                              |
| Asus X555UQ                       | [Link](https://github.com/loyio/Asus-X555UQ-hackintosh)      |                                                              | Broadcom BCM94360HMB Wi-Fi card, OpenCore supports Big Sur                     |
| Asus X556UAK                      | [Link](https://github.com/sumukshashidhar/asus-x556-uak-efi-configuration) |                                                              |                                                              |
| Asus X556UJ                       | [Link](https://github.com/milanista18/ASUSX556UJ)            |                                                              |                                                              |
| Asus X556UQ                       | [Link](https://github.com/IlhamSevensky/ASUS-X556UQ-HACKINTOSH) |                                                              | A556U                                                        |
| Asus X556UV                       | [Link](https://github.com/Amview/ASUS-X556UV-Hackintosh)     |                                                              |                                                              |
| Asus X75VC-TY056D                 | [Link](https://github.com/Jesterjke/ASUS-X75VC-Hackintosh)   |                                                              |                                                              |
| Asus X751LJ                       |                                                              |                                                              |                                                              |
| Asus ZenBook series                 | [Link](https://github.com/hieplpvip/Asus-ZENBOOK-HACKINTOSH) | [Link](https://www.tonymacx86.com/threads/guide-Asus-zenbook-using-clover-uefi-hotpatch.257448/) | Supported models: UX310 - UX330 - UX330<br />UX410 - UX430 - UX430   |
| Asus ZenBook Flip UX360UAK        | [Link](https://github.com/Frizz925/UX360UAK-Hackintosh)      | [Link](https://github.com/Frizz925/UX360UAK-Hackintosh/blob/master/README.md) |                                                              |
| Asus ZenBook UX32VD               | [Link](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh) | [Link](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh/blob/master/readme.md) | Asus UX32VD                                                  |
| Asus ZenBook UX305FA              | [Link](https://github.com/nganhquoc95/clover-ux305fa) [Link](https://github.com/lehoa1806/UX305FA-OpenCore) |                                                              |                                                              |
| Asus ZenBook UX305UA              | [Link](https://github.com/aryamawb/asus-ux305ua-hackintosh)  |                                                              |                                                              |
| Asus ZenBook UX330UAK             | [Link](https://github.com/Rybo713/UX330UA-macOS)             | [Link](https://github.com/Rybo713/UX330UA-macOS/blob/master/README.md) | Asus UX330UAK (Kabylake)                                    |
| Asus Zenbook UX331                | [Link](https://github.com/VortexisTV/Asus-Zenbook-UX331-Hackintosh) |                                                              |                                                              |
| Asus Zenbook UX433FN              | [Link](https://github.com/letanga/UX433FN-OpenCore-EFI)      |                                                              |                                                              |
| Asus Zenbook UX450FDX             | [Link](https://github.com/xvAcid/Hackintosh_Zenbook_UX450FDX) |                                                              |                                                              |
| ASUS Zenbook UM3402YA | [Link](https://github.com/redhevil/ASUS-UM3402YA-Hackintosh) | | Ryzen 7 5825U / Vega 8 / Sequoia / MT7922 |
| Asus Zenbook UX463F | [Link](https://github.com/MSzturc/ASUS-Zenbook-Flip-UX463-OpenCore) | | |
| Asus Zenbook 3 UX490              | [Link](https://github.com/VillenaDeveloper/asus-ux490-hackintosh) |                                                              |                                                              |
| STRIX B550 | [Link](https://github.com/Emanuele-Chiummo/hackintosh-b550f-ryzen7-rx6900xt) |  | OpenCore | ryzen7 | AMD Radeon rx6900 |
| PRIME Z390 | [Link](https://github.com/petrouv/Hackintosh-ASUS-PRIME-Z390-A-i3-8350K-UHD630) |  | OpenCore | i3-8350K |
| PRIME Z370 | [Link](https://github.com/ratan-ops/EFI) |  | OpenCore | i7-9700F | Intel UHD Graphics |
| Tahoe-OC Asus-TUF-A15-FA506IHRB | [Link](https://github.com/MiskaWasTaken/Tahoe-OC-EFI-Asus-TUF-A15-FA506IHRB) |  | OpenCore | Ryzen 5 4600H | NVIDIA GTX 1650 |
| PRIME H310M | [Link](https://github.com/tuananh511/EFI-ASUS-PRIME-H310M-E-R2.0) |  | OpenCore | i3-9100F | NVIDIA GTX 1060 |
| Asus-K53SC | [Link](https://github.com/MIAMIcooler/Asus-K53SC-OpenCore) |  | OpenCore |
| Asus-Zenbook13 | [Link](https://github.com/brodsbytes/Asus-Zenbook13-Hackintosh-EFI) |  | OpenCore |
| ASUS-TUF-FX504GE | [Link](https://github.com/Sanqing678/ASUS-TUF-FX504GE-Hackintosh) [Link](https://github.com/yisonsam/FX504GE-Tahoe-Hackintosh) |  | OpenCore | i7-8750H | Intel UHD Graphics |
| ASUS-TUF-GAMING-FX506LH | [Link](https://github.com/vinzelato/ASUS-TUF-GAMING-FX506LH-HACKINTOSH) |  | OpenCore | i5-10300H | NVIDIA GTX 1650 |
| Monterey-ASUS-GL552VX | [Link](https://github.com/aquistusfami/Monterey-ASUS-GL552VX-Hackintosh) |  | OpenCore | i5-6300HQ | Intel HD Graphics |
| ASUS zx50jx4200                   | [Link](https://github.com/sxz799/zx50jx4200_hackintosh)      |                                                              |                                                              |
| ASUS A407UB                       | [Link](https://github.com/xinguisoft/Hackintosh-EFI-Asus-A407UB/) |                                                              |                                                              |
| ASUS ROG Strix G (2020)           | [Link](https://github.com/664235822/EFI-OpenCore)            |                                                              |                                                              |
| ASUS ROG Strix SCAR 3                | [Link](https://github.com/DongLinghe/ROG-SCAR-III-Hackintosh-EFI) |                                                              |                                                              |
| ASUS ROG Strix G (2021)           | [Link](https://github.com/JOJOJ812/G531-hackintosh)          |                                                              |                                                              |
| Asus Vivobook 15 X1504ZA | [Link](https://github.com/jigyanshu-codes/ASUS-X1504ZA-AlderLake-Hackintosh) | | i5-1235U / Iris Xe 1536MB / Tahoe 26.7.2 + Sequoia + Sonoma |
| Asus VivoBook X1405ZA | [Link](https://github.com/Chylla555/ASUS-VivoBook-X1405ZA-Hackintosh-Tahoe) | | i3-1215U / Alder Lake / Tahoe 26 / OC 1.0.9 / MacBookPro16,2 |
| Asus VivoBook X510URR | [Link](https://github.com/framework-res/hackintosh-asus-vivobook-x510urr-tahoe) | | macOS Tahoe 26.x |
| Asus VivoBook 16X (K3605 / X1605) | [Link](https://github.com/Heitorpoggi/ASUS-VivoBook-16X-Hackintosh-) | | i5-12500H / Iris Xe 80EU / Tahoe |
| Asus TUF Gaming F15 FX507VV | [Link](https://github.com/leoxu0507-glitch/asus-fx507vv-tahoe-hackintosh) | | i7-13700H / RTX 4060 Metal 3 / AX201 / Tahoe (archived) |
| ASUS ROG Zephyrus G14 GA402XV (2023) | [Link](https://github.com/LLYSZY/GA402XV-Hackintosh-Sequoia) | [Link](https://github.com/LLYSZY/GA402XV-Hackintosh-Sequoia/blob/main/README.md) | Ryzen 9 7940HS / RTX 4060 NullMoth 2.9 / Sequoia 15.8.1 |
| ASUS Vivobook M3401QA (VivobookPro14) | [Link](https://github.com/islingyaoa/ASUS-M3401QA-Hackintosh-5800) | | Ryzen 7 5800H / Vega 8 / AX210 / 2880x1800 90Hz OLED / Tahoe |
| ASUS Vivobook Pro 14X OLED M7400QC | [Link](https://github.com/s17765152890-gif/asus-m7400qc-oled-brightness-case) | | Ryzen 7 5800H / NootedRed / OLED brightness AUX fix + keyboard backlight SSDT / Sequoia 15.8.1 |
| Asus Zenbook S 16 UM5606WA | [Link](https://github.com/NarYuki/zenbook-s16-um5606wa-hackintosh) | | Ryzen AI 9 HX 370 / Radeon 890M / Sequoia 15 usable, Tahoe unstable / OC 1.0.8 |
| Asus Vivobook 16X M1603QA | [Link](https://github.com/thejoker95/Ryzentosh-Asus-Vivobook-M1603QA-Ryzen-7-5800HS) | | Ryzen 7 5800HS / Radeon 1638 / Tahoe (Metal acceleration works, GPU resets unstable) |
| Asus Vivobook 15 M1502YA | [Link](https://github.com/jacksproject/Vivobook-15-M1502YA-Hackintosh) | | Ryzen 7 7730U / Vega 8 / NootedRed 0.9.0 / MT7902 Wi-Fi / Tahoe |
| Asus X451CAP | [Link](https://github.com/XeroMz69/hackintosh-x451cap) | | i3-3217U / HD 4000 / ALC270 / OC 1.0.8 / Sonoma 14.8.9 (OCLP root patch, experimental) |
| Asus Vivobook X1605VA | [Link](https://github.com/samuelnotfound/Asus-X1605VA-Hackintosh-Tahoe) | | i5-13500H and i9-13900H versions / Iris Xe (WhateverXe Graphics 0.4.6 + WhateverXe.kext 0.8.7) / MT7902 unstable / Sequoia & Tahoe / ASUS Control panel (BIOS 305) + Projects/ASUS touchpad UEFI driver / fingerprint unsupported |
| ASUS ExpertBook B1402CBA | [Link](https://github.com/kohakutiger/ASUS-B1402CBA-AlderLake-Hackintosh) | | i5-1235U / UHD 4628 Metal 2 / S0i3 deep sleep / native HDMI / ALC256 / Intel Wi-Fi AirDrop / Tahoe 26.7.3 |
| Asus Tianxuan A15 FA507UV | [Link](https://github.com/shir0ki/FA507UV-Hackintosh) | | Ryzen 7 8845H + RTX 4060 / AX210 / ALC256 internal audio unavailable / NullMoth 3.3 / Tahoe 26.7.3 / MacBookPro16,2 |
| ASUS Vivobook 14 X1404ZA | [Link](https://github.com/380holic/x1404za-efi-hackintosh) | | i5-1235U Alder Lake / Iris Xe 1536MB (WhateverXe 0.7.0 patched + Graphics 0.4.0 / Metal 2) / AppleALC layout 41 / MT7902 WTLWireless + SimpleMtkBtFw/Patcher + BlueToolFixup / macOS version not stated in README / MacBookPro16,2 |
| ASUS ExpertBook B1 B1403CVA | [Link](https://github.com/qtungnui07/core-5-120u-hackintosh) | | Core 5 120U (2P+8E)/ Iris Xe 1536MB (WhateverXe 0.9.0 patched + Graphics 0.4.6 + XeVP9 / Metal 2)/ CpuTopologyRebuild + ctrsmt=full + CPUFriend 1.3.0 / ALC256 layout 48 (SimpleHDA 1.0.3)/ AX211 itlwm 2.3.0 + HeliPort / PixArt ASUP1200 I2C / Sequoia 15.8.5 & Tahoe 26.7.5 / MacBookPro16,2 |
| ASUS Vivobook 15 OLED K3502ZA | [Link](https://github.com/rongchuan17/ASUS-K3502ZA-Hackintosh) | | NootedGreen v32 baseline ASUS-K3502ZA-20261223-v32 / ForbiddenItlwm / Tahoe 26.7.1 (25G241) / MacBookPro16,2 (CPU/GPU not stated in README) |
| ASUS TUF Gaming F15 FX506HC | [Link](https://github.com/iamstarboyyy/FX506HC-Tahoe) [Link](https://github.com/eun0115/TUF-Gaming-F15-FX506HC-Hackintosh) | | i5-11400H / UHD 620 + RTX 3050 / Tahoe 26.7.3 + Sequoia 15.8.5 / MacBookPro16,2 |
| ASUS ZenBook UX333FN | [Link](https://github.com/denizkaldirimci/ASUS-Zenbook-UX333FN-Hackintosh) | | i7-8565U / UHD 620 / MX150 / Sonoma 14.8 |
| ASUS Tianxuan 6 Pro FA608PM | [Link](https://github.com/RivYayoi/FA608PM-Hackintosh-Drivers) | | Ryzen 9 8940HX / Radeon 610M + RTX 5060 dual-screen mirroring / RTL8852CE / Tahoe 26.7.5 / OC 1.0.9 |
| ASUS ZenBook Pro Duo 15 OLED UX582 | [Link](https://github.com/magnaprog/ASUS-ZenBook-Pro-Duo-15-OLED-UX582-Hackintosh) | | i9-10980HK / UHD 630 + RTX 3070 (disabled to save power) / ScreenPad Plus / Tahoe 26.7.5 |

### DELL

| Model                                   | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **More Alienware models**               | [Link](https://github.com/RockJesus/Alienware-Hackintosh) [Link](https://github.com/RockJesus/rockjesus)    |                                                              | Quoted from a repository maintained by RockJesus |
| Alienware 17 R4 i7-7700HQ                  | [Link](https://github.com/RockJesus/Alienware-17-R4-I7-7700HQ-MacOS-High-Sierra) | [Link](https://github.com/RockJesus/Alienware-17-R4-I7-7700HQ-MacOS-High-Sierra/blob/master/README.md) | Alienware 17 R4, Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Alienware Aurora-R7                        | [Link](https://github.com/jianghaizhi/DELL-Alienware-Aurora-R7-macOS) |                                                              |                                                              |
| Alienware-Aurora-R6/R7/R8                  | [Link](https://github.com/jianghaizhi/DELL-Alienware-Aurora-R7-macOS) |                                                              |                                                              |
| Alienware M15R2 | [Link](https://github.com/wfx1024/Alienware-M15-ALW15M-D4501B-hackintosh-opencore) | | |
| Dell Latitude E7440                        | [Link](https://github.com/ameeno/Dell-E7440-Hackintosh)      |                                                              |                                                              |
| Dell G3 3500                               | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/DELL/G3%2015%203500%20i7-10750h) |                                                              |                                                              |
| Dell G3 3579                               | [Link](https://github.com/tonyleelyy/OpenCore-Hackintosh-Dell-G3-3579) [Link](https://github.com/MicalShow/DELL-G3-3579-Opencore-Big-Sur) [Link](https://github.com/VersionZKP2356/Dell-G3-3579-OpenCore-Boot-File) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell G3 3590                               | [Link](https://github.com/shadowsss/hackintosh-Dell-3590)    |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell G3 3779                               | [Link](https://github.com/djlucas123456/Dell-G3-3779-Mojave-Catalina-Clover-) |                                                              |                                                              |
| Dell G5 5500                               | [Link](https://github.com/Forever331/Dell_G5_5500_Hackintosh_OpenCore) |                                                              |                                                              |
| Dell G5 5587                               | [Link](https://github.com/Sosueyakiko/Clover_EFI-For-DELL-G5-5587) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com);  |
| Dell G7 7588                               | [Link](https://github.com/geraldoandradee/Hackintosh-Dell-G7-7588) [Link](https://github.com/flyfeng2002/FYQ-Hackintosh) [Link](https://github.com/Juan-VC/Hackintosh-macOS-Dell-G7-7588) [Link](https://github.com/aksm-unmei/g7-7588-hackintosh) |                                                              | Recommended Wi-Fi card: DW1560 (BCM94352Zchipset), Fenvi BCM94352Z / BCM94360NG                              |
| Dell Inspiron 14 5447                      | [Link](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh) | [Link](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh/blob/master/README.md) | Dell-Ins-14-5447                                             |
| Dell Inspiron 14 7447                      | [Link](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh) | [Link](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh/blob/master/README.md) | Dell-Inspiron-14-7447                                        |
| Dell Inspiron 15 7000 (i7-8550U)           | [Link](https://github.com/athlonreg/Dell-Inspiron-15-7000-i7-8550u) |                                                              |                                                              |
| Dell Inspiron 3421                         | [Link](https://github.com/LocTran016/EFI)                    |                                                              |                                                              |
| Dell Inspiron 3442                         | [Link](https://github.com/kkzzhizhou/Dell-3443-Hackintosh)   | [Link](https://github.com/kkzzhizhou/Dell-3443-Hackintosh/blob/master/README.md) | Dell 3443                                                    |
| Dell Inspiron 15 3511 | [Link](https://github.com/aditdotid/Hackintosh-Dell-Inspiron-15-3511) | | OpenCore + install image |
| Dell Inspiron 14 Plus 7430 | [Link](https://github.com/asmpupil/dell-inspiron-14-plus-7430-hackintosh) | | OC EFI + build notes |
| Dell Inspiron 3443                         | [Link](https://github.com/kkzzhizhou/Dell-3443-Hackintosh)   |                                                              |                                                              |
| Dell Inspriron 3459 | [Link](https://github.com/DUr3n/Dell-3459-OC) | | |
| Dell Inspriron 14 3467                     | [Link](https://github.com/b4iterdev/opencore-dell-inspriron-14-3467) |                                                              |                                                              |
| Dell Inspiron 3481                         | [Link](https://github.com/M3ggy-NX/Dell-Inspiron-3481-EFI-Opencore) |                                                              |                                                              |
| Dell Inspiron 3543                         | [Link](https://github.com/meikeeit/Hackintosh_Dell3543)      |                                                              |                                                              |
| Dell Inspiron 3559                         | [Link](https://github.com/WenQinghua/dell-Inspiron-3559-EFI) |                                                              |                                                              |
| Dell Inspiron 15 3567                      | [Link](https://github.com/osx86-ijb/Dell-Inspiron-15-3567-7th-Gen-Core-i3-7100u-macOS-BigSur) |                                                              |                                                              |
| Dell Inspiron 3568                         | [Link](https://github.com/YGQ8988/dell-3568)                 | [Link](https://github.com/YGQ8988/dell-3568)                 | Dell Inspiron 3568                                           |
| Dell Inspirion 15 3576                     | [Link](https://github.com/rootpx404/Dell-Inspirion-15-3576-OPenCore-efi) |                                                              |                                                              |
| Dell Inspiron 3583                         | [Link](https://github.com/Dhroko/HackintoshDell3583)         |                                                              |                                                              |
| Dell Inspiron 3647 | [Link](https://github.com/renanjoppert1/EFI_DELL_INSPIRON_3647_I5) | | |
| Dell Inspiron 3670                         | [Link](https://github.com/gopnikak47/Vostro3670_OpenCore)                                                             |                                                              |                                                              |
| Dell Inspiron 15R N5110 | [Link](https://github.com/Doregon/Inspiron-N5110-SNDB-Hackintosh) | | |
| Dell Inspiron 5370                         | [Link](https://github.com/dreamwhite/dell-inspiron-5370-hackintosh) |                                                              |                                                              |
| Dell Inspiron 14 5400 2-in-1               | [Link](https://github.com/robmagario/DELL-Inspiron-14-5400-2-in-1-LAPTOP-EFI) |                                                              | i3-1005G1                                                    |
| Dell Inspiron 5420                         | [Link](https://github.com/jasper-wan/Dell-Inspiron-5420-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 5447                         | [Link](https://github.com/SinhLv/Dell-Ins-14-5447-hackintosh) [Link](https://github.com/Jay-Wang-zechong/inspiron-14-5447-hacintosh-EFI-clover) |                                                              |                                                              |
| Dell Inspiron 5458 | [Link](https://github.com/icarolim/efi-Dell5458-OC-Monterey) | | |
| Dell Inspiron 5459                         | [Link](https://github.com/lzhoang2601/Dell-Insprison-5459-Hackintosh) [Link](https://github.com/juanxcueva/Dell-inspiron-5459-EFI) |                                                              |                                                              |
| Dell Inspiron 5488                         | [Link](https://github.com/daggeryu/DELL-inspiron-5488)       |                                                              |                                                              |
| Dell Inspiron 5491 2in1                    | [Link](https://github.com/Speeedo83/Dell-Inspiron-5491-2in1-Hakintosh) |                                                              |                                                              |
| Dell Inspiron 5493 / 5593 | [Link](https://github.com/xzz024/OC7.1-EFI-For-Dell-5593-Bigsur) | | |
| Dell Inspiron 5537                         | [Link](https://github.com/thedeadfish59/Dell_Inspiron_5537-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 5548 (4528S)                  | [Link](https://github.com/yuppiesnotzhuhao/Hackintosh-Dell-Inspiron-5548) |                                                              |                                                              |
| Dell Inspiron 5557                         | [Link](https://github.com/Mr-Zhang-1/dell5557-bigsur-OC)     |                                                              | i5-6200U Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 5558                         | [Link](https://github.com/jance-hui/DELL-5558-EFI)           |                                                              |                                                              |
| Dell Inspiron 5559                         | [Link](https://github.com/YuZhangWang/Dell-Inspiron-i5-5559-Clover) |                                                              | Dell 5559                                                    |
|  |  | |  |
| Dell Inspiron 5566                         | [Link](https://github.com/matheusliraofficial/inspiron-5566-hackintosh) |                                                              |                                                              |
| Dell Inspiron 5567                         | [Link](https://github.com/MuntashirAkon/HackintoshDellInspiron5567) |                                                              | i3-7100u, Intel HD620                                        |
| Dell Inspiron 15-5567                         | [Link](https://github.com/DellZHackintosh/Dell-Inspiron-5567-OpenCore) |                                                              |                                                              |
| Dell Inspiron 5570                         | [Link](https://github.com/Mateo1234454545/Dell-5570-hackintosh) [Link](https://github.com/stayboogy/Hackintosh_Dell-Inspiron-5570_Catalina) |                                                              |                                                              |
| Dell Inspiron 5577                         | [Link](https://github.com/imAmouse/Clover-EFI-For-Dell-5577) [Link](https://github.com/Wmyaaa/Dell5577-hackintosh) |                                                              | Wmyaaa build: i5-7300HQ / HD 630 / GTX 1050 4G disabled / macOS 10.12–12 / ALC256 + BCM94360CD |
| Dell Inspiron 5579 | [Link](https://github.com/trytosleep-354/Dell-Inspiron5579-2in1-Laptop-Hackintosh-BigSur11.1) | | |
| Dell Inspiron 5584                         | [Link](https://github.com/Hackintoshlifeit/DELL-Inspiron-5584) |                                                              |                                                              |
| Dell Inspiron 5593 | [Link](https://github.com/xzz024/OC7.1-EFI-For-Dell-5593-Bigsur) | | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 5680                         | [Link](https://github.com/EulerBlind/Dell-5680-EFI) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com);  |
| Dell Inspiron 7348                         | [Link](https://github.com/MoozIiSP/dell-7348-hackintosh)     |                                                              |                                                              |
| Dell Inspiron 7391                         | [Link](https://github.com/NotMexican/Dell-Inspiron-7391-Opencore-EFI) |                                                              |                                                              |
| Dell Inspiron 14 7447 Pandora              | [Link](https://github.com/Am1nCmd/Dell-Inspiron-14-7447-Pandora-Hackintosh) |                                                              |                                                              |
| Dell Inspiron 7460 and 7560                 | [Link](https://github.com/xzhih/dell-7460-7560-hackintosh) [Link](https://github.com/HowieHye/Dell-7460-Hackintosh-OC)<br />[Link](https://github.com/allinu/Dell-7560-OC) | [Link](https://github.com/xzhih/dell-7460-7560-hackintosh/blob/master/README.md) | Dell 7460 and 7560, recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com)<br /> |
| Dell Inspiron 7472                         | [Link](https://github.com/ic005k/DELL7472)                   |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Dell Inspiron 7472/7572                    | [Link](https://github.com/lyngogogog/Dell-7472-7572-Hackintosh-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 7501 | [Link](https://github.com/jamieernest/Dell-Inspiron-7501-Hackintosh) | | Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| Dell Inspiron 7537                         | [Link](https://github.com/Abbasm234/Dell-Inspiron-7537-Opencore-EFI) [Link](https://github.com/mino389/opencore-EFI-for-dell-7537-4210u-haswell) |                                                              |                                                              |
| Dell Inspiron 7548                         |                                                              |                                                              |                                                              |
| Dell Inspiron 7559                         | [Link](https://github.com/JiangHoumin/Dell_G3_3579_Hackintosh) <br />[Link](https://github.com/fengwenhua/dell-7559-hackintosh) [Link](https://github.com/worship76/dell7559_Hackintosh_BigSur) |                                                              | Dell 7559, Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Inspiron 7560                         | [Link](https://github.com/ashishcomputing/Dell-Inspiron-7560-Hackintosh-Opencore) |                                                              |                                                              |
| Dell Inspiron 7567                         | [Link](https://github.com/Doapeat/Dell7567) [Link](https://github.com/osx86-ijb/osx86-ijb-Dell-Inspiron-15-7567-macOS-BigSur)<br />[Link](https://github.com/seathasky/Dell-Inspiron-7567-OC) [Link](https://github.com/mishailovic/Hackintosh-Dell-7567-OpenCore_Monterey) | [Link](https://github.com/mishailovic/Hackintosh-Dell-7567-OpenCore_Monterey/blob/main/README.md)                                                             |                                                              |
| Dell Inspiron 7570                         | [Link](https://github.com/duongle305/Dell-7570-Hackintosh)   |                                                              |                                                              |
| Dell Inspiron 7577                         | [Link](https://github.com/yakimka/Hackintosh-Dell-7577) [Link](https://github.com/lersy/Dell-7577-Hackintosh-macos-Opencore) |                                                              |                                                              |
| Dell Inspiron 7580 | [Link](https://github.com/queensferryme/Hackintosh-Dell-7580) [Link](https://github.com/ppjjhh/Hackintosh-Dell-Inspiron-7580) [Link](https://github.com/appstor678/Dell-Inspiron-15-7580-Hackintosh) | | Links 1 and 2 support `Big Sur`; link 3 is Whiskey Lake i5-8265U / MX150 disabled / Sonoma–Sequoia |
| Dell Inspiron 15 7580 (i5-8265U) | [Link](https://github.com/appstor678/Dell-Inspiron-15-7580-Hackintosh) | | i5-8265U / MX150 disabled / Sonoma stable, Sequoia experimental / OC 1.0.6 |
| Dell Inspiron 13Z 5323 | [Link](https://github.com/eun0115/Inspiron-13Z-5323-Hackintosh) | | i3-3217U / Monterey 12 / OC |
| Dell Inspiron 7586 | [Link](https://github.com/hacker1024/Dell-Inspiron-7586-Hackintosh) | | |
| Dell Inspiron 7590                         | [Link](https://github.com/lcyf9102s/dell-inspiron7590-i5-1050-hackintosh-cloverEFI) [Link](https://github.com/Pinming/Dell-Inspiron-7590-Hackintosh-Opencore)  <br /> [Link](https://github.com/vcvvvc/Dell-Inspiron-7590-Ventura) [Link](https://github.com/vcvvvc/Dell-Inspiron-7590-Monterey) [Link](https://github.com/vcvvvc/Dell-Inspiron-7590-OpenCore) |                                                              | Link 2 supports `Big Sur` Link 3 supports `Ventura` Link 4 supports `Monterey`                                        |
| Dell Inspiron 7591                         | [Link](https://github.com/tctien342/Dell-Inspiron-7591-Hackintosh) [Link](https://github.com/Skimige/Inspiron-759x-Hackintosh) [Link](https://github.com/Pinming/Dell-Inspiron-7590-Hackintosh-Opencore) |                                                              | Link 3 supports `Big Sur`                                         |
| Dell Latitude 3400 | [Link](https://github.com/davidfreitas-dev/EFI-Dell-Latitude-3400) | | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell Latitude 3410 | [Link](https://github.com/WHCMrShi/Dell-Latitude-3410_Hackintosh) | |  |
| Dell Latitude 3440                         | [Link](https://github.com/Yash-Garg/OpenCore-Latitude3440-EFI) |                                                              |                                                              |
| Dell Latitude 3940 | [Link](https://github.com/BAHaunt/Dell-Latitude-3490-i5-7200u-Hackintosh) |  | OpenCore | i5-7200u | Intel HD Graphics |
| Dell Latitude 5175 | [Link](https://github.com/Shaw-fung/dell-5175-efi-opencore-oc) | | |
| Dell Latitude E5270                        | [Link](https://github.com/ijiki16/Dell-Latitude-E5270-OpenCore) |                                                              |                                                              |
| Dell Latitude 5300 | [Link](https://github.com/ahianf/dell-latitude-5300-hackintosh) [Link](https://github.com/Multi-Thee-Man/Dell-Latitude-5300-Hackintosh) | | Sequoia / Tahoe |
| Dell Latitude 5310 | [Link](https://github.com/daniel-pro/Latitude-5310-EFI) | | |
| Dell Latitude 5410 | [Link](https://github.com/jixifydev/opencore-dell-latitude-5410) [Link](https://github.com/k0d1r/Dell-Latitude-5410-OpenCore-EFI) [Link](https://github.com/amane1234/Latitude-5410-Opencore) |  | OpenCore<br />amane1234 build: P98G007; the same EFI also covers the 5310 / Sequoia + ForbiddenItlwm / CFG-Lock and DVMT must be unlocked first |
| Dell Latitude 5411                         | [Link](https://github.com/MokkaSchnalle/macOS-Dell-5411-5511) |                                                              |                                                              |
| Dell Latitude 5490 | [Link](https://github.com/BluePurplePro/Dell-Latitude-5490-8th-gen-Kaby-Lake-Refresh-Hackintosh) |  | OpenCore | i5-8250U | Intel UHD Graphics |
| Dell Latitude 5511                         | [Link](https://github.com/MokkaSchnalle/macOS-Dell-5411-5511) |                                                              |                                                              |
| Dell Latitude E5270                        | [Link](https://github.com/ijiki16/Dell-Latitude-E5270-OpenCore) |                                                              |                                                              |
| Dell Latitude E5280                        | [Link](https://github.com/xx569029747/EFI-For-Dell-Latitude-5280) |                                                              |                                                              |
| Dell Latitude E5290                        | [Link](https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER) | [Link](https://github.https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER/blob/master/README.md) | Dell-Latitude-5290                                           |
| Dell Latitude 5290 2-in-1                  | [Link](https://github.com/laelsirus/Dell-Latitude-5290-2-in-1-UHD620-iGPU-CLOVER) [Link](https://github.com/laofeng0476/dell-5290-hackintosh-efi) |                                                              | Link 2: i5-8250U / Ventura 13.7.8 / MacBookPro15,2 |
| Dell Latitude 7400 2-in-1 | [Link](https://github.com/ian11nhl/Dell-Latitude-7400-2-in-1-Hackintosh-Opencore) | | OpenCore |
| Dell Latitude 7400 | [Link](https://github.com/rodofrias/Dell-Latitude-7400-Hackintosh) | | i7-8665U / UHD 620 / Tahoe / OC 1.0.6 |
| Dell Inspiron 14 Plus 7430 | [Link](https://github.com/asmpupil/dell-inspiron-14-plus-7430-hackintosh) | | OC EFI + build notes |
| Dell PowerEdge T40 | [Link](https://github.com/diatyo/dell-poweredge-t40-hackintosh) | | OC 1.0.9 / Sequoia |
| Dell Latitude E5400                        | [Link](https://github.com/gouiferda/dell-5400-hackintoch) [Link](https://github.com/Awjii/dell-latitude-5400-hackintosh) [Link](https://github.com/XenuPH/dell-latitude-5400)    |                                                              |                                                              |
| Dell Latitude E5430                        | [Link](https://github.com/osx86-ijb/Dell-Latitude-e5430-3rd-Gen-Core-i5-3210m-macOS-BigSur) |                                                              |                                                              |
| Dell Latitude E5440                        | [Link](https://github.com/alf45tar/Latitude-E5440-EFI-Partition) |                                                              | Dell E5440                                                   |
| Dell Latitude E5470                        | [Link](https://github.com/txt1994/dell_latitude5470_i7-6820hq) |                                                              |                                                              |
| Dell Latitude E5480 | [Link](https://github.com/anunna/Dell_Latitude_5480_EFI_OC) | | |
| Dell Latitude E5490                        | [Link](https://github.com/lijun215021/DELL-5490-hackintosh) [Link](https://github.com/novseje/dell-latitude-5490-hackintosh-clover) |                                                              |                                                              |
| Dell Latitude E5570 | [Link](https://github.com/misa198/dell-latitude-e5570-hackintosh) | | |
| Dell Latitude E5590 | [Link](https://github.com/marousis/Dell-5590-MacOS) [Link](https://github.com/mr-watterson/hackintosh-dell-5590) | | |
| Dell Latitude E5591                        | [Link](https://github.com/geowoden/DELL-Latitude-5591_osx-clover) |                                                              |                                                              |
| Dell Latitude E6230 | [Link](https://github.com/Hayafumi/dell-latitude-e6230-opencore) | | |
| Dell Latitude E6330                        |                                                              |                                                              |                                                              |
| Dell Latitude E6400 | [Link](https://github.com/ionbarbun-debug/Hackintosh-Dell-latitude-E6400) | | Clover legacy boot / 2 GB limited to Snow Leopard-Lion, 4 GB + Quadro NVS 160M runs High Sierra |
| Dell Latitude E6430                        | [Link](https://github.com/kinoute/Hack-Dell-Latitude-E6430)  |                                                              |                                                              |
| Dell Latitude E6440 | [Link](https://github.com/afzl-wtu/Dell-E6440-Opencore-EFI) | | |
| Dell Latitude E7250                        | [Link](https://github.com/SkyrilHD/Dell-E7250-Hackintosh)    |                                                              |                                                              |
| Dell Latitude E7280                        | [Link](https://github.com/Lorys89/DELL_LATITUDE_7280) |
| Dell Latitude 7285 | [Link](https://github.com/widmonstertony/Dell-Latitude-7285-Hackintosh) | | |                                                              |                                                              |
| Dell Latitude E7370                        | [Link](https://github.com/mikeTOliu/dell-latitude7370-Hackintosh-EFI-backup) [Link](https://github.com/gazzmanzx6/OC_Dell_Latitude_7370) |                                                              |                                                              |
| Dell Latitude E7390                        | [Link](https://github.com/Swung0x48/Dell-Latitude-7490-Hackintosh-EFI) [Link](https://github.com/PurpleCrumpets/Hackintosh-Dell-Latitude-7390-2-in-1-OpenCore-EFI) [Link](https://github.com/guozenghuang/latitude-E7390-hackintosh) |                                                              | Based on the Latitude 7490. Not guaranteed to work on the 7390 (open an issue for 7390 questions). |
| Dell Latitude 7210 | [Link](https://github.com/catp123g/Dell-Latitude-7210-OpenCore-Monterey) [Link](https://github.com/kuloryan1/dell-7210-hackintosh) |  | OpenCore | i7-10610U / Sonoma + Sequoia |
| Dell Latitude 5580 | [Link](https://github.com/ixmaelx/Dell-Latitude-5580-Hackintosh) |  | OpenCore | i7-7820HQ | Intel HD Graphics |
| Dell Latitude 7410 | [Link](https://github.com/abbasabidii/Dell-Latitude-7410-Hackintosh-OC) | |  |
| Dell Latitude E7440                        | [Link](https://github.com/ameeno/Dell-E7440-Hackintosh)      |                                                              |                                                              |
| Dell Latitude E7450                        | [Link](https://github.com/rahmadsandy/Dell-E7450-DW1530-Catalina) |                                                              |                                                              |
| Dell Latitude E7470                        | [Link](https://github.com/adityabakare/macOS-Dell-Latitude-E7470) |                                                              | Works on the PRECISION 7710      |
| Dell Latitude E7480                        | [Link](https://github.com/TranNgocKhoa/Dell-Latitude-E7480-Hackintosh) [Link](https://github.com/Lovely-XPP/Dell-Latitude-E7480-Hackintosh)|                                                              |                                                              |
| Dell Latitude E7490                        | [Link](https://github.com/Swung0x48/Dell-Latitude-7490-Hackintosh-EFI) |                                                              |                                                              |
| Dell Latitude 7420 | [Link](https://github.com/log1cs/opencore-latitude7200) [Link](https://github.com/amirrhamzh/Dell-Latitude-7420-EFI) |  | OpenCore / i5-1145G7 + Iris Xe / Sequoia 15.8.3 / OC 1.0.8 |
| Dell Latitude 7290 | [Link](https://github.com/Chopper12320/Latitude7290Hackintosh) |  | i7 vPro quad-core / UHD 620 / Sequoia 15.8 / stock Intel Wi-Fi |
| Dell OptiPlex 780 | [Link](https://github.com/Lost-Entrepreneur439/optiplex-780-mt-hackintosh) |  | OpenCore |
| DELL Optiplex 3040 | [Link](https://github.com/Sanqing678/DELL-Optiplex-3040-Hackintosh) |  | OpenCore | i5-6600T | Intel HD Graphics |
| Dell OptiPlex 3020 MT | [Link](https://github.com/mokk731/Dell-Optiplex-3020MT-OpenCore-EFI) | | Up to  Monterey 12 |
| Dell Latitude 7480 | [Link](https://github.com/agmonetti/Hackintosh-Dell-Latitude-7480) |  | OpenCore | i7-7600U | Intel HD Graphics |
| Dell OptiPlex 3050                         | [Link](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI) [Link](https://github.com/superleeyom/Hackintosh-Dell-OptiPlex-3050-OpenCore)<br />[Link](https://github.com/Xhichn/Hackbook_MECHREVO_Umi_Pro_II) | [Link](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI/blob/master/README.md) |                                                              |
| Dell OptiPlex 3060                         | [Link](https://github.com/Drovosek01/hackintosh_DELL_OptiPlex_3060_i5-8500) |                                                              |                                                              |
| Dell OptiPlex 3060 MFF                     | [Link](https://github.com/Lorys89/DELL_OPTIPLEX_3060_MFF)    |                                                              |                                                              |
| Dell Optiplex 5040                         | [Link](https://github.com/lsc1978/Optiplex-5040-EFI-OC) [Link](https://github.com/lsc1978/Optiplex-5040-EFI-CLOVER) |                                                              |                                                              |
| Dell Optiplex 7020                         | [Link](https://github.com/zearp/optimac)                     |                                                              |                                                              |
| Dell OptiPlex 7070 MFF                     | [Link](https://github.com/liaoyudong2/Dell-7070-mff-hackintosh) [Link](https://github.com/WT2072861996/DELL-OptiPlex-7070-OpenCore1.0) | [Link](https://github.com/webleon/Hackintosh-OptiPlex-7070-MFF)                                                              |  OpenCore, supports Big Sur / Monterey                                                           |
| Dell OptiPlex 5070 MFF | [Link](https://github.com/amiter/opencore-dell-optiplex-5070-micro) | | 5070 / 7070 MFF / OpenCore |
| Dell OptiPlex 7070 SFF                     | [Link](https://github.com/webleon/Hackintosh-OptiPlex-7070-SFF) |                                                              | OpenCore, supports Big Sur / Monterey                                                             |
| Dell OptiPlex 9020                         | [Link](https://github.com/kyroschow/Dell-Optiplex-9020-Hackintosh-Clover-EFI) |                                                              |                                                              |
| Dell OptiPlex 9020 USFF                    | [Link](https://github.com/Lorys89/DELL_OPTIPLEX_9020_USFF)   |                                                              |                                                              |
| Dell OptiPlex 9020 OpenCore                | [Link](https://github.com/li3p/dell-optiplex-9020-hackintosh-opencore) [Link](https://github.com/Giorgioheinz/optiplex9020-tahoe-opencore-efi) | [Link](https://github.com/li3p/dell-optiplex-9020-hackintosh-opencore/blob/master/README.md) | Supports all MT/SFF/USFF/Micro models                              |
| Dell Precision 5510                        | [Link](https://github.com/soulomoon/Dell-Precision-5510-OSX) [Link](https://github.com/PLChinDev/Dell-Precision-5510-Mojave) [Link](https://github.com/harshavardhanr05/Dell-Precision-5510-Opencore-Tahoe) |                                                              | Dell-Precision-5510<br />Link 3 supports  Tahoe / Sequoia |
| Dell Precision 5560 | [Link](https://github.com/tueminh192/Dell-5560-Hackintosh) | |  |
| Dell Precision 5591                        | [Link](https://github.com/n0faith/Dell-Precision-5591-Hackintosh) |                                                              |                                                              |
| Dell Precision 5540 | [Link](https://github.com/sambow23/Dell-Precision-5540-macOS) | | i7-9850H / UHD 630 + Quadro T1000 / AC 9260 / Sequoia 15.7.5 / 15.6" 4K touchscreen / NixOS macOS dual boot |
| Dell Precision M3800<br />Dell XPS 15-9530 | [Link](https://github.com/syscl/M3800)                       | [Link](https://github.com/syscl/M3800/blob/M3800/README.md)  | Dell M3800 and XPS 9530                                       |
| Dell Precision 7520 | [Link](https://github.com/TECHNIKVERBOT/Dell-Precision-7520-OpenCore) |  |  |
| DELL VOSTRO 14 3401 | [Link](https://github.com/callmeumm/Dell-Vostro-14-3401-Hackintosh) | | |
| Dell Vostro 3468                           | [Link](https://github.com/ahianf/dell-vostro-3468-hackintosh) |                                                              |                                                              |
| Dell Vostro 3490                           | [Link](https://github.com/FaneCH/Vostro-3490-hackintosh) [Link](https://github.com/StefanChimu/Vostro-3490-hackintosh) |                                                              | I5-10210u                                                    |
| Dell Vostro 3568                           | [Link](https://github.com/hsed-sys/vostro-3568-clover-efi)   |                                                              |                                                              |
| Dell Vostro 3578                           | [Link](https://github.com/ABCDFAS/dell-vostro-3578-hackintosh-clover-efi) [Link](https://github.com/ABCDFAS/hackintosh-vostro-3578-opencore-EFI) |                                                              |                                                              |
| Dell Vostro 3667 | [Link](https://github.com/Goodmorningmm/Hacktonish-Vostro-3667-EFI) | | |
| Dell Vostro 5370                           | [Link](https://github.com/hellmonky/Hackintosh/tree/master/dell-vostro-5370) |                                                              |                                                              |
| Dell Vostro 5471                           | [Link](https://github.com/Lorys89/DELL_VOSTRO_5471)          |                                                              |                                                              |
| Dell Vostro 5401 (ICE-LAKE)                | [Link](https://github.com/Lorys89/Dell_Vostro_5401-ICE-LAKE) |                                                              |                                                              |
| Dell Latitude 5401 | [Link](https://github.com/TeksuSiK/hackintosh-5401) | | i7-9850H / UHD 630 / Fenvi BCM94360NG / Sequoia 15.5 / OC 1.0.5 + OCLP / SMBIOS MacBookPro16,3 (repo archived) |
| Dell Vostro 14 5490                        | [Link](https://github.com/msdnna/Dell-Vostro-14-5490-Hackintosh) |                                                              | i5-10210U / **i7-10510U**                                    |
| Dell Vostro 5568                           | [Link](https://github.com/dungnt11/dell-5568-efi-10.15.6)    |                                                              |                                                              |
| Dell Vostro 5581                           | [Link](https://github.com/nghetienhiep/Dell-Vostro-5581-Hackintosh) |                                                              |                                                              |
| Dell Vostro 5590 | [Link](https://github.com/andreibleortu/Dell-Vostro-5590-Hackintosh-EFI) | | Reportedly works with  Inspiron 5490/5498/5590/5598 |
| Dell XPS 15 7590                           | [Link](https://github.com/daliansky/XPS15-7590-Hackintosh) [Link](https://github.com/gorquan/OC-XPS-7590) [Link](https://github.com/rickyramadhan/xps-15-7590-hackintosh-opencore) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Dell XPS13 9343                            | [Link](https://github.com/SiGae/macOS-Mojave-on-xps-13-9343) | [Link](https://github.com/haos001/XPS13-9343-Clover)         |                                                              |
| Dell XPS 9350                              | [Link](https://github.com/syscl/XPS9350-macOS) [Link](https://github.com/andrerds/efi-big-sur-mb-asus-M5A97) | [Link](https://github.com/syscl/XPS9350-macOS/blob/master/README.md) | Dell XPS 9350                                                |
| Dell XPS 9360                              | [Link](https://github.com/KurococLiu/DELL-XPS13-9360) [Link](https://github.com/hoanX/xps13-9360-i7-7560u)<br />[Link](https://github.com/ymmshi/XPS-9360) [Link](https://github.com/MasonGao/XPS-9360-Hackintosh) <br />[Link](https://github.com/the-marcus/XPS-9360-hackintosh) [Link](https://github.com/the-darkvoid/XPS9360-macOS) <br />[Link](https://github.com/0xHJK/XPS13-9360-i5-8250U-macOS) [Link](https://github.com/samuelshi/XPS13-9360) | [Link](https://github.com/ymmshi/XPS-9360/blob/master/README.md) | Dell XPS 9360, Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Dell XPS 9370                              | [Link](https://github.com/jieelin/XPS9370-Hackintosh)        |                                                              |                                                              |
| Dell XPS 9380                              | [Link](https://github.com/wdubaiyu/Hackintosh-Dell-XPS-9380) |                                                              |                                                              |
| Dell XPS 15 9500 | [Link](https://github.com/zspherez/Dell-XPS-9500-4K-UHD-Monterey) [Link](https://github.com/jkbuha/XPS-9500-CometLake-OpenCore) | | 4K<br />jkbuha build Tahoe 26.2 / OC 1.0.7 / MacBookAir9,1 |
| Dell Precision 5550 | [Link](https://github.com/SanelL112/precision-5550-hackintosh-tahoe) | | i7-10750H / UHD 630 / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,1 |
| Dell XPS 13 7390 | [Link](https://github.com/Markus-StLine/xps13-7390-tahoe) | | i7-10510U / UHD 630 / AX200 / Tahoe 26.7.3 / OC 1.0.8 |
| Dell XPS 13 9310 | [Link](https://github.com/cuadra8998/Dell-XPS-9310-Hackintosh-OpenCore) | | i7-1185G7 / Iris Xe / ALC289 SoundWire / Tahoe / OC 1.0.9 |
| Dell XPS 15 9520 | [Link](https://github.com/jkbuha/XPS-9520-AlderLake-OpenCore) | | i9-12900HK / Alder Lake / Ventura 13.6.9 / OC 1.0.1 / MacBookAir9,1 |
| Dell XPS 15 9530 (2023) | [Link](https://github.com/maxt1907/dell-xps-9530-hackintosh) | | i7-13700H / Iris Xe A7A0 / WhateverXe DSC / Tahoe 26.7.3 |
| Dell XPS 15z (L511z) | [Link](https://github.com/jkbuha/XPS-15z-SandyBridge-OpenCore) | | Sandy Bridge / Monterey 12.7.6 / OC 1.0.3 / MacBookPro8,2 |
| Dell XPS 9530                              | [Link](https://github.com/the-darkvoid/XPS9530-OSX/tree/10.13) | [Link](https://www.tonymacx86.com/threads/guide-dell-xps-9530-clover-uefi-hotpatch.235558/) | XPS 9530                                                     |
| Dell XPS 9550                              | [Link](https://github.com/wmchris/DellXPS15-9550-OSX) [Link](https://github.com/corenel/XPS9550-macOS)[Link](https://github.com/xxxzc/xps15-9550-macos) | [Link](https://github.com/wmchris/DellXPS15-9550-OSX/blob/10.14/README.md) [Link](https://github.com/corenel/XPS9550-macOS/blob/master/README.md) | Dell XPS 9550                                                |
| Dell XPS 9559                              | [Link](https://github.com/darwinboaventura/Dell-XPS-9559-EFIs) |                                                              |                                                              |
| Dell XPS 9560                              | [Link](https://github.com/gunslinger23/XPS15-9560-High-Sierra) | [Link](https://github.com/gunslinger23/XPS15-9560-High-Sierra/blob/master/README.md) | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 9570                              | [Link](https://github.com/Xigtun/xps-9570-mojave) [Link](https://github.com/bavariancake/XPS9570-macOS) <br />[Link](https://github.com/LuletterSoul/Dell-XPS-15-9570-macOS-Mojave) |                                                              | Thanks: [LuletterSoul](https://github.com/LuletterSoul) Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 13 9300                           | [Link](https://github.com/leon0410898/XPS13-9300-hackintosh) |                                                              | i7-1065G7                                                    |
| Dell Inspiron 7586                           | [Link](https://github.com/hacker1024/Dell-Inspiron-7586-Hackintosh) |                                                              |                                                    |
| Dell G7 7588                              | [Link](https://github.com/rex-lapis/Hackintosh-Dell-G7-7588-OpenCore) [Link](https://github.com/abnerteles-it2a/Dell-G7-7588-Hackintosh-Tahoe) |                                                              |                                                              |
| Dell Precision 7530 7540 7730 7740                  | [Link](https://github.com/lulu-gh/Dell-Precision-E7530-Prototype-OpenCore) |                                                              |       The default is the 7530 engineering-sample EFI; read the notes before installing on retail units. The default config supports the AMD dGPU; disable it or swap hardware when using the iGPU.        |
| Dell Precision 7740 (retail) | [Link](https://github.com/lingion/Dell-Precision-7740-OpenCore-EFI) | [Link](https://github.com/lingion/Dell-Precision-7740-OpenCore-EFI/blob/main/README.md) | i7-9750H + AMD WX7130 hybrid graphics, S3 sleep, OpenCore |
| Dell-Optiplex-3020MT | [Link](https://github.com/mokk731/Dell-Optiplex-3020MT-OpenCore-EFI) |  | OpenCore | i5-4570S | Intel HD Graphics |
| opencore-efi | [Link](https://github.com/silviuardeleann/opencore-efi) |  | OpenCore |
| Dell-Inspiron-14-5490 | [Link](https://github.com/l1n-dev/Dell-Inspiron-14-5490-OpenCore) |  | OpenCore | i5-10210U | Intel UHD Graphics |
| Dortania | [Link](https://github.com/IMAXZ/OpenCore-Dortania-EFI) |  | OpenCore | Ryzen 5 3600X |
| Dell-Latitude-7490 | [Link](https://github.com/Spikesee3/Dell-Latitude-7490-EFI-Hackintosh) |  |  |
| Gigabyte Z370XP | [Link](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z370XP-SLI-i7-8700-RX-590-iGPU-BCM94360-20260710-PUBLIC) |  | OpenCore | i7-8700 | Intel UHD Graphics |
| Dell Inspiron 14 7472 | [Link](https://github.com/kaelthasmanu/EFI-Hackintosh-Dell7472) | | UHD 620 / Tahoe / OC (i5-8250U-class Kaby Lake platform) |
| Precision T1700 | [Link](https://github.com/Lost-Entrepreneur439/precision-t1700-hackintosh) |  | OpenCore | Xeon |
| Dell Latitude 5320 | [Link](https://github.com/riffallday/Dell-5320-Hackintosh) |  | i5-1135G7 / Iris Xe / macOS Tahoe 26.7.1 / daily-drivable |
| Dell Vostro 3420 | [Link](https://github.com/yangweijie/Dell-Vostro-3420-Hackintosh) |  | i5-1135G7 / Iris Xe / Tahoe 26.7.2 / internal display + Wi-Fi + BT + sleep |
| Dell i5-1240P (Iris Xe) | [Link](https://github.com/axiao11aa/Hackintosh-i5-1240P-IrisXe-EFI) | | i5-1240P / Iris Xe 8086:46A6 1536MB (Metal 2) / 16GB / 2560×1600 eDP / WhateverXe 0.8.0 + WhateverXe Graphics 0.4.1 (AppleIntelTGLCompat) / AirportItlwm + Intel Bluetooth / SimpleHDA 1.0.3 / Tahoe 26.7.4 / MacBookPro16,2 (sluggish in daily use) |
| Dell Precision 5520 | [Link](https://github.com/GUNNERSx/Dell-Precision5520-hackintosh) |  | OC 1.0.8 / Win+macOS+Ubuntu triple boot / MacBookPro16,4 |
| Dell Inspiron 15 5510 | [Link](https://github.com/ClaudevanAndrade/Dell-Inspiron-5510-Hackintosh) | | i7-11390H Tiger Lake-H35 / Iris Xe 8086:9A49 + MX450 10DE:1F97 / 32GB / ALC236 layout 69 (AppleALC + SimpleHDA) / WhateverXe 0.9.0 Custom Dell V5.4 + Graphics 0.4.6 + NullMoth/NVOffload / Goodix 1.0.0 fingerprint (not Touch ID) / CNVi 8086:A0F0 / OC 1.0.8 / Tahoe 26.7.3 (25G342) / MacBookPro16,2 (docs and patches only, no EFI included) |
| Dell Precision 3551 | [Link](https://github.com/becoolio/Precision-3551-Hackintosh) | | i5-10400H Comet Lake-H / UHD 630 fb 0x3EA50009 (Metal 3) / 32GB DDR4-2933 / ALC236 layout 11 (alcid=11 -igfxblr) / I219-LM + CNVi / PrecisionHID I2C touchpad / OC 1.0.9 / Sequoia 15.8.3 / MacBookPro16,1 |
| Dell Latitude 3300 | [Link](https://github.com/tyom1ch/Dell-3300-Hackintosh-EFI) | | i5-8265U / UHD 620 / ALC236 / CNVi / Sequoia 15.8.5 / OC 1.0.6 / MacBookPro15,2 |
| Dell Vostro 16 5630 | [Link](https://github.com/stonecoble97-arch/Dell-Vostro-5630-Hackintosh) | | i7-1360P / Iris Xe / Tahoe / built-in digital microphone fix + SMBIOS generation script |
| Inspiron 3505 | [Link](https://github.com/zimboU73/inspiron3505mac) | | R5 3450U / Vega 8 2GB / 8GB DDR4 / macOS 12 Monterey / MacBookPro16,2 / Experimental |

### Gigabyte

| Model           | Repository                                                 | Guide                                                                    | Notes |
| ------------------ | -------------------------------------------------------- | --------------------------------------------------------------------------- | ---- |
| for H310 | [Link](https://github.com/artsbyankit/hackintosh-opencore-guides) |  | OpenCore | i5-8400 | AMD Radeon RX 6600 |
| Aorus Z790 | [Link](https://github.com/maxpicelli/EFI-Clover-5173-Aorus-Z790-Elite-AX-Aorus-RX-6900-XT) |  | Clover | i9-13900K | AMD Radeon RX 6900 |
| Gigabyte Aero 15X  | [Link](https://github.com/zacmks/Hackintosh-Aero-15X)    | [Link](https://github.com/zacmks/Hackintosh-Aero-15X/blob/master/README.md) |      |
| Gigabyte Aero 15W  | [Link](https://github.com/Errrneist/Hackintosh-Aero-15W) |                                                                             |      |
| GIGABYTE B560M | [Link](https://github.com/krismint/GIGABYTE-B560M-11500-RX6800) |  | OpenCore | i5-11500 | AMD Radeon RX6800 |
| GIGABYTE B650M-D3HP | [Link](https://github.com/akirakani-kei/7950X-6650XT-B650M-Hackintosh) |  | OpenCore | Ryzen 9 7950X |
| COLORFIRE B650M | [Link](https://github.com/KawaiiHachimi/B650M-9900X-7800XT-hackintosh) | | Ryzen 9 9900X + RX 7800 XT / Tahoe 26.7.x |
| Gigabyte Sabre 15K | [Link](https://github.com/gnehs/Sabre15KClover)          |                                                                             |      |
| Gigabyte Z490 Visison | [Link](https://github.com/5T33Z0/Gigabyte-Z490-Vision-G-Hackintosh-OpenCore) |  | OpenCore | i9-10850K |
| Gigabyte-Z390M-GAMING | [Link](https://github.com/BenjaminX/Hackintosh-Gigabyte-Z390M-GAMING)          |                                                                             |      |

### Hasee

| Model                                  | Repository                                                     | Guide                                           | Notes                                                         |
| ----------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------------------------------ |
| Hasee A480B                                | [Link](https://github.com/wklxd/A480B)                       |                                                    |                                                              |
| Hasee K610D-i5D3                           | [Link](https://github.com/1zilc/K610d-i5-d3-10.14.5-efi-clover) |                                                    |                                                              |
| Hasee K650D                                | [Link](https://github.com/wklesss/k650D-Hackintosh)          |                                                    | Hasee K650D                                                   |
| Hasee K650D-SL5S1                          | [Link](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1800662) | [Link](https://blog.nyaasu.top/front-end/111.html) | The EFI is partially working; Wi-Fi and battery are not driven                     |
| Hasee K650D-i5D2                           | [Link](https://github.com/ivothgle/Hackintosh)               |                                                    |                                                              |
| Hasee K670C-g6a1                           | [Link](https://github.com/nitokris/nb50tg-opencore)          |                                                    | Clevo nb50tg                                                  |
| Hasee K670D (Clevo W650KJ1/KK1) | [Link](https://github.com/celeron633/HASEE-K670D_Hackintosh) | | i5-9500 / UHD 630 / Tahoe 26 under testing / OC 1.0.8 |
| Hasee K680E-G6D1                           | [Link](https://github.com/Vnzen/Hackintosh_hasee_k680e-g6d1_clover) [Link](https://github.com/zhboat/k680e-g6d1_Hackintosh) |                                                    |                                                              |
| Hasee K770E-i7D1                           | [Link](https://github.com/Gitawake/Hasee-K770e-i7-D1-Clover) |                                                    | Barebone: Clevo P170SM-A                                    |
| Hasee Z6-SL5D1                             | [Link](https://github.com/Measureless/Hackintosh_Hasee_Z6-SL5D1) |                                                    | Barebone: Clevo N151RD-HM170                               |
| Hasee Z7-KP7D1 <br> Z7-KP7S1               | [Link](https://github.com/ConnersHua/Clevo-P65xHP-Hackintosh) [Link](https://github.com/hevervie/Hackintosh_HASEE_Z6-KP7S1)<br />[Link](https://github.com/houyp1116/Z7-KP7S1-EFI) |                                                    | Barebone: Clevo P65xHP                                      |
| Hasee Z7-SP5D1                             | [Link](https://github.com/moonheart/Hackintosh-P65xRP6-Z7-SP5D1) |                                                    |                                                              |
| Hasee Z7 (M)-KP7/5GZ                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CN6X, GK5CN5X                            |
| Hasee Z7 (M)-KP7/5Z                         | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CN6X, GK5CN5X                            |
| Hasee Z7-KP7EC                             | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GJ5CN64                                     |
| Hasee Z7 (M)-KP7/5GC                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GJ5CN64, GI5CN54, by @kirainmoe             |
| Hasee Z7M-KP5GC                            | [Link](https://github.com/CharlesZhou959/Hasee-Z7M-KP5GC-Hackintosh) |                                                    | Barebone: Tongfang GI5CN54, by @CharlesZhou959                 |
| Hasee Z7 (M)-KP7/5GA                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GJ5CN64, GI5CN54                            |
| Hasee Z7 (M)-KP7/5GE                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GJ5CN64, GI5CN54                            |
| Hasee Z7 (M)-KP7/5GH                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GJ5CN64, GI5CN54                            |
| Hasee Z7-CT7/5GK                           | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CP6X                                     |
| Hasee Z7-CT7PRO | [Link](https://github.com/gawinwong/Hackintosh) | [Link](https://github.com/gawinwong/Hackintosh/blob/main/Docs/%E5%AE%89%E8%A3%85%E6%95%99%E7%A8%8B.md) | i7-9750H / UHD 630 + GTX 1660 Ti / HM370 / barebone PB50_70RF (RDRC) |
| Hasee Z7M-CT7GS                            | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CP5X                                     |
| Hasee Z7 (M)-CT7/5GA                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CP6V, GK5CP5V                            |
| Hasee Z7 (M)-CT7/5VH                        | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK5CP6V, GK5CP5V                            |
| Hasee G7-CT7VK                             | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK7CP6R                                     |
| Hasee G7-CT7RA                             | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)    | [Link](https://www.bilibili.com/video/av81263778)  | Barebone: Tongfang GK7CP6R                                     |
| Kodlix GD70 (Hasee OEM) | [Link](https://github.com/stefanospin7/kodlix-gd70-hackintosh-tahoe) | | i7-12650H / macOS Tahoe 26.7.2 / OC 1.0.8 / experimental (GPU hang + wake issues) |
| Hasee Z7 (M)-CT7/5NA                        | [Link](https://github.com/bufsnake/Z7-CT7NA-HackIntosh)      |                                                    | Barebone: Clevo NH50Rx                                     |
| Hasee Z7 (M)-CT7/5NA (NK/NT)                | [Link](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [Link](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | Barebone: Clevo NH5xRD/RC/RA/RH (Q)                          |
| Hasee G7-CT7NA (NK/NT)                     | [Link](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [Link](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | Barebone: Clevo NH70RD_RC_RA_RH (Q)                          |
| Hasee G8-CT7NA (NK/NT)                     | [Link](https://github.com/a328661276/Clevo-NH50-NH70-Hackintosh-macOS10.15.3) [Link](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | Barebone: Clevo NH70RD_RC_RA_RH (Q)                          |
| Hasee G8-CU7NA                             | [Link](https://github.com/caoying827/OC)                     |                                                    | Barebone NHxxDCDD                                              |
| Hasee GX8-CP5/CR6                          | [Link](https://github.com/JokerHYC/P775TM-HACKINTOSH)        |                                                    | Barebone: Clevo P775TM <br> Also covers 10-series GPU laptops on the same Clevo P775TM chassis such as Terrans Force X711 and Shinelon V87 |
| Hasee Z6-KP7S1                             | [Link](https://github.com/hevervie/Hackintosh_HASEE_Z6-KP7S1) |                                                    |                                                              |
| Hasee ZX7-CP5SC                            | [Link](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [Link](https://bavelee.cn/archives/60.html)        | Barebone: Clevo NB50/60 TJ1/TK1                             |
| Hasee ZX6-CP5S1                            | [Link](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [Link](https://bavelee.cn/archives/60.html)        | Barebone: Clevo NB50/60 TJ1/TK1                             |
| Hasee ZX6-CU5DA                            | [Link](https://github.com/ludas114343/ZX6-CU5DA-Hackintosh-EFI) | | OpenCore EFI (repo contains EFI only, macOS version not stated)              |
| Hasee K680E-G6E3/G6D3                      | [Link](https://github.com/bavelee/NB5TK1_TJ1-Hackintosh/)    | [Link](https://bavelee.cn/archives/60.html)        | Barebone: Clevo NB50/60 TJ1/TK1                             |
| Hasee TX7-CT5DS                            | [Link](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1843619&highlight=%C9%F1%D6%DB) |                                                    | Barebone: Clevo N960TC                                      |
| Hasee Z7M-KP7GT                            | [Link](https://github.com/Xin9912/Hackintosh)                |                                                    |                                                              |
| Hases-z7-kp7sc                            | [Link](https://github.com/Bluestar-coder/Hases-z7-kp7sc-10.15.4-OC) |                                                    |                                                              |
| Hasee U47T1                                | [Link](https://github.com/zhuchuanwu/haseeu47t1)             |                                                    |                                                              |
| Hasee T96E                                 | [Link](https://github.com/L0ngxhn/Hackintosh-Hasee-T96E)     |                                                    | Barebone: Clevo P950EP6                                     |
| Hasee K590S                                | [Link](https://github.com/JokerHYC/K590S-HACKINTOSH)         |                                                    | Barebone: Clevo W350ET                                     |
| Hasee Z7 (M)-CT7 (5NA/NK/NT)/G7/G8-CT7-NA-NK | [Link](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) |                                                    | Barebone: Clevo NH50, NH70Rx series                           |
| Hasee Z7-SP7S2                             | [Link](https://github.com/tilkofjin/blackMac) [Link](https://github.com/tilkofjin/HASEE-Z7-SP7S2-BigSur) |                                                    |                                                              |
| Hasee Z8-CT7NA | [Link](https://github.com/z744dx79jq-ux/shenzhou-z8-ct7na-hackintosh) | | i7-9750H / UHD 630 + RTX 2060 NullMoth 1401 / MacBookPro16,1 / macOS 15.8.3 / BIOS 1.07.12 do not flash 1.07.13 |

### HP

| Model                                        | Repository                                                     | Guide                                                     | Notes                                                         |
| ----------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| HP ProBook 4x30s | [Link](https://github.com/ubihazard/probook-4x30s-oc) |  | OpenCore |
| HP 15s-dy0xxx | [Link](https://github.com/Emilelu/Hackintosh-EFI-HP-15s-dy0xxx) | | i7-8565U / UHD 620 / Tahoe |
| HP 15s-du1040tx | [Link](https://github.com/Nguyen12345tt/OpenCore-HP-15s-du1040tx-hackintosh) | | OC / macOS |
| HP ZBook Power G10 | [Link](https://github.com/EnormousKnob/zbook-g10-hackintosh) | | i7-13700H / Tahoe / eDP internal-display fix |
| HP ENVY x360 13-bf0xxx | [Link](https://github.com/lamjiidii1/HP-Envy-X360-13bf0xxx-EFI) | | Sequoia 15.8.2 / Tahoe 26.7.1 |
| HP EliteBook 830 G7 (Tahoe) | [Link](https://github.com/reyaansh-mishra/HP-Elitebook-G7-830-Hackintosh) | | Measured on macOS Tahoe |
| HP EliteBook x360 1030 G3 | [Link](https://github.com/Spgtx/hp-elitebook-1030-g3-hackintosh) | | macOS Sequoia + Kali dual boot / custom ACPI patches |
| HP Elite x2 1012 G2 | [Link](https://github.com/yjmd2222/HP-Elite-X2-1012-G2-Hackintosh) | | i5-7300U / HD 620 / BCM94360NG / 2736x1824 / archived (Thunderbolt 3 see separate branch) |
| HP ProBook 450 | [Link](https://github.com/ksajolaer/HP-ProBook-450-G1-EFI) |  | OpenCore |
| Galaxy-Book-5-Ultra-7-NT750XHD | [Link](https://github.com/NiSeullent/EFI-Galaxy-Book-5-Ultra-7-NT750XHD) |  | OpenCore |
| c1073d | [Link](https://github.com/br3zil/HP-Pavilion-Gaming-15-ec1073dx-EFI) |  | OpenCore | Ryzen 5 4600H | NVIDIA GTX 1650 |
| HP ProBook 4x40s | [Link](https://github.com/ubihazard/probook-4x40s-oc) |  | OpenCore |
| AIERXUAN-Z2 | [Link](https://github.com/Sanqing678/AIERXUAN-Z2-Hackintosh) |  | OpenCore | i7-8750H | NVIDIA GTX 1050 |
| Amd-Ryzen-3500U | [Link](https://github.com/IM-SPYBOY/Amd-Ryzen-3500U-Hackintosh-) |  | OpenCore | Ryzen 3500U |
| hckintosh_AMD 13 | [Link](https://github.com/luuconghoangnam/hckintosh_AMD_MacOS13) |  | OpenCore | Ryzen 7 5700U |
| Ryzen 7 5700U NootedRed guide | [Link](https://github.com/tonyreeldev/ryzen-5700u-hackintosh-graphics) |  | NootedRed version & settings tested |
| b0009a | [Link](https://github.com/fk0u/hp-victus-15-amd-hackintosh) |  | OpenCore | Ryzen 5 5600H | NVIDIA GTX 1650 |
| For-ProDesk-600-G3-Mini | [Link](https://github.com/MaximilianoVorphal/OpenCore-Hackintosh-EFI-For-ProDesk-600-G3-Mini) |  | OpenCore | Intel HD Graphics |
| HP ProBook/EliteBook<br />ZBook series            | [Link](https://github.com/RehabMan/HP-ProBook-4x30s-DSDT-Patch) | [Link](https://www.tonymacx86.com/threads/guide-hp-probook-elitebook-zbook-using-clover-uefi-hotpatch.261719/) | All models except the 8x60W, 8x70W series;<br />2nd-gen CPUs and older only support up to 10.13.x |
| HP Envy Haswell J/K/Q/N<br />laptops         | [Link](https://github.com/RehabMan/HP-Envy-DSDT-Patch)       | [Link](https://www.tonymacx86.com/threads/guide-hp-envy-haswell-series-j-k-q-n-using-clover-uefi.261724/) | 4th-gen Envy models only                                            |
| HP 14S-FQ1000NA                                 | [Link](https://github.com/vijinho/OpenCore-HP14S-FQ1000NA)   |                                                              | AMD Ryzen 5500U                                              |
| HP 15 BS661TX                                   | [Link](https://github.com/sortedcord/hp15bs661tx-hackintosh) |                                                              |                                                              |
| HP 15 D062TU                                    | [Link](https://github.com/khanhtran-cse/hp-15-d062tu-hackintosh) |                                                              |                                                              |
| HP 15 da0004tu                                  | [Link](https://github.com/Flashminat0/hp-15-da0004tu-notbook-big-sur-efi) |                                                              |                                                              |
| HP Zbook G1                                     | [Link](https://github.com/Thatisjigen/OC_Zbook-G1-Big-Sur)   |                                                              |                                                              |
| HP Zbook 15 G2                                  | [Link](https://github.com/cmc3svn/opencore-zbook-15-g2)      |                                                              |                                                              |
| HP 15G BR011TX                                  | [Link](https://github.com/SahilSonar/hackintosh-hp-15g-br011tx) |                                                              |                                                              |
| HP Laptop 14S-DQ1013TU                          |                                                              |                                                              |                                                              |
| HP Laptop 15-da0233ur                           | [Link](https://github.com/DmitriyyyyS/Hackintosh-HP-Laptop-15-da0233ur) |                                                              | i3-7020U                                                     |
| HP Notebook AY073TU                             | [Link](https://github.com/tueminh192/HP-AY073TU-Hackintosh)  |                                                              |                                                              |
| HP Notebook bp1xx                               | [Link](https://github.com/XcHeeZTeam/hackintosh)             |                                                              |                                                              |
| HP Notebook 15ac001tx                           | [Link](https://github.com/lehuutrung1412/Hackintosh-HP-Laptop) |                                                              |                                                              |
| HP 17 BY0062ST                                  | [Link](https://github.com/emilevirus/HP-BY00000-HACKINTOSH)  |                                                              |                                                              |
| HP Envy 13 ad024TU                              | [Link](https://github.com/Astrobr/HackintoshForEnvy13-ad0xx) |                                                              |                                                              |
| HP Envy 13 ad1xxx                               | [Link](https://github.com/ArisHub/Hackintosh_Envy13_10.13.6-10.14.4) | [Link](https://github.com/ArisHub/Hackintosh_Envy13_10.13.6/blob/master/README.md) | HP envy13                                                  |
| HP Envy 13 model ah0002la                       | [Link](https://github.com/jomarnavarro/hp-envy-clover)       |                                                              |                                                              |
| HP Envy15 as109tu                               | [Link](https://github.com/TianNes/Hackintosh-Clover)         |                                                              |                                                              |
| HP Envy 15 as110tu                              | [Link](https://github.com/wing-ho/HP-AS110TU-Hackintosh)     |                                                              |                                                              |
| HP Envy x360 15-aq160sa                         |                                                              |                                                              |                                                              |
| HP ENVY x360 - 15-bp103tx                       | [Link](https://github.com/jay1060950003/HP_ENVY_OC)          |                                                              |                                                              |
| HP Envy DV6 7303ef                              |                                                              |                                                              |                                                              |
| HP Omen AX205                                   | [Link](https://github.com/donxp/HP-OMEN-AX205-HACKINTOSH)    |                                                              |                                                              |
| Hp Omen Ce020tx                                 | [Link](https://github.com/thanatath/hp-omen-ce020tx-mojave-osx) |                                                              |                                                              |
| HP Omen Laptop 15-ce0xx                         | [Link](https://github.com/t-shao/-Hackintosh-OMEN_by_HP_Laptop_15-ce0xx) |                                                              |                                                              |
| HP 250 G2                                       | [Link](https://github.com/MrPotatoBobx/hp250g2opencore)      |                                                              |                                                              |
| HP 250 G6                                       | [Link](https://github.com/snajdovski/HP-250-G6-Mojave-EFI) [Link](https://github.com/Baio1977/HP-250-G6-Kabylake) |                                                              |                                                              |
| HP 348 G5                                       | [Link](https://github.com/zsakvo/hp-348-g5-hackintosh)       |                                                              |                                                              |
| HP Probook 430 G3                               | [Link](https://github.com/mdraan1/HP-Probook-430-G3-macos)   | [Link](https://github.com/Human7900/macOS-HP-Probook-430-G3-Resources) |                                                              |
| HP Probook 430 G5                               |                                                              |                                                              |                                                              |
| HP ProBook 430 G6                               | [Link](https://github.com/YGQ8988/HP-ProBook430G6)           |                                                              | i5-8265U with the internal Micron NVMe SSD removed (this drive is not recognized)               |
| HP ProBook 440 G2                               |                                                              |                                                              |                                                              |
| HP ProBook 440 G3                               | [Link](https://github.com/code0Artuh/EFI-Probook-440-G3)     |                                                              |                                                              |
| HP Probook 440 G6                               | [Link](https://github.com/fjh1997/HP_Probook_440_G6_hackintosh) |                                                              |                                                              |
| HP ProBook 440 G8 | [Link](https://github.com/prantopream420/HP-ProBook-440-G8-Hackintosh-Tahoe) | | i5-1135G7 / Iris Xe / Tahoe 26 / WhateverXe + AMFIAnchor / OC 1.0.9 |
| HP ProBook 440 G11 | [Link](https://github.com/Zmr27732-png/HP-ProBook-440-G11-Hackintosh) [Link](https://github.com/whynusn/hp-probook-440-g11-macos26-mtl) | | Core Ultra 5 125H / Meteor Lake / Tahoe 26.7.4 / HybridPM |
| HP ZBook 15 G1 | [Link](https://github.com/houyanwei/zbook15g1-hackintosh-guide) | | i5-4300M / HD 4600 + Quadro K1100M / Sequoia 15.8.4 / BCM94360HMB |
| HP Probook 450 G5                               | [Link](https://github.com/Flashminat0/hp-probook-450-g5-big-sur-opencore-efi-files) [Link](https://github.com/skippydream/HP-ProBook-450-G5-Kabylake-R) |                                                              |                                                              |
| HP ProBook 470 G1                               | [Link](https://github.com/mavethee/Hackintosh-OpenCore-HP-ProBook-470-G1) |                                                              |                                                              |
| HP ProBook 650 G1                               | [Link](https://github.com/Hologos/hackintosh-hp-probook-650-g1) |                                                              |                                                              |
| HP Elitebook 820 G3                             | [Link](https://github.com/Fenix46/efi_hp_820g3_monterey)     |                                                              |                                                              |
| HP Elitebook 830 G7                             | [Link](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) |                                                              |                                                              |
| HP Elitebook 840-G1                             | [Link](https://github.com/blint01/hackintosh-mojave-HP-840-G1) | [Link](https://github.com/blint01/hackintosh-mojave-HP-840-G1/blob/master/README.md) |                                                              |
| HP Elitebook 840 G2                             | [Link](https://github.com/AktasC/Hackintosh-Elitebook-840-G2-Broadwell) |                                                              |                                                              |
| HP EliteBook 840 G3                             | [Link](https://github.com/GGorAA/Hackintosh-840) [Link](https://github.com/Innoxious/hackintosh-hp-840-g3-intel-ac8260) [Link](https://github.com/justuche224/HP-EliteBook-840-G3-Hackintosh) |                                                              | Big Sur / Tahoe 26.7.5 (IOAudioHDA + ECEnabler fixes audio, Bluetooth and battery) |
| HP EliteBook 840 G4                             | [Link](https://github.com/XXCoreRangerX/Hackintosh-HP-EliteBook-840-G4) |                                                              |                                                              |
| HP EliteBook 840 G6                             | [Link](https://github.com/mahdose/Hackintosh-HP-EliteBook-840-G6) [Link](https://github.com/bangmujer/hp-elitebook-840-g6-hackintosh) |                                                              | macOS 26.4 (IntelSSTDMIC fixes internal microphone + HPQuantaUVCFix fixes camera) |
| HP EliteBook 840 G7                             | [Link](https://github.com/pdff/Hackintosh-HP-Elitebook840G7) [Link](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) [Link](https://github.com/RumiDaNeko/HP-EliteBook-840-G7-Hackintosh-EFI) |                                                              |                                                              |
| HP EliteBook 850 G5                             | [Link](https://github.com/kinoute/Hack-HP-EliteBook-850-G5)  |                                                              |                                                              |
| HP EliteBook 850 G4 | [Link](https://github.com/Lost-Entrepreneur439/elitebook-850-g4-hackintosh) | | Ventura / OC |
| HP Elitebook 850 G7                             | [Link](https://github.com/adrianjagielak/HP-Elitebook-850-G7-Hackintosh) |                                                              |                                                              |
| HP EliteBook Folio 9470m                        | [Link](https://github.com/hackintosh107/Hackintosh-OpenCore-HP-9470m-1366x768) [Link](https://github.com/hackintosh107/Hackintosh-OpenCore-HP-9470m-1600x900) |                                                              |                                                              |
| HP Elitebook 9480m                              | [Link](https://github.com/mrpapersonic/hp-eb-9480m-oc-efi)   |                                                              |                                                              |
| HP EliteBook Folio 1040 G3                      | [Link](https://github.com/meciu/HP-EliteBook-Folio-1040-G3-OpenCore) |                                                              |                                                              |
| HP EliteBook 1040 G4                            | [Link](https://github.com/AustinBoath/HP-EliteBook-1040-G4-Hackintosh) |                                                              |                                                              |
| HP prodesk 600g1-DM/800g1-DM                    | [Link](https://github.com/LomotHo/Hackintosh-600g1-DM-4670t) |                                                              |                                                              |
| HP Pavilion 14-al061nr                          | [Link](https://github.com/ipwndev/14-al061nr-hackintosh)     |                                                              |                                                              |
| HP Pavilion x360 14-dw1036tu | [Link](https://github.com/omsoni-codes/HP-Pavilion-x360-14dw1036tu-EFI) | | Xe-LP / Metal 2 / Tahoe + Sequoia |
| HP 14s-dq5xxx | [Link](https://github.com/AbyanDimas/HP-14s-dq5xxx-Hackintosh) | | i3-1215U / UHD 96EU / RTL8822CE / Sonoma 14.8.9 / OC 1.0.8 (personal project, not for general use) |
| HP Pavilion 14-bf033tx                          | [Link](https://github.com/zo98/HP-Pavilion-14-bf033tx-efi)   |                                                              |                                                              |
| HP Pavilion 14-CE2072NL                         | [Link](https://github.com/1alessandro1/HP-Pavilion-CE2072NL-macOS/blob/main/README.md) |                                                              |                                                              |
| HP Pavilion Laptop 14-ce3xxx                    | [Link](https://github.com/MuziShaoxing/HP-Pavilion-Laptop-14-ce3xxx-1035G1) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| HP Pavilion 14-v011tx                           | [Link](https://github.com/PangeranWiguan/HP-Pavilion-14-v011tx-Opencore-EFI) |                                                              |                                                              |
| HP Pavilion 15an051dx                           | [Link](https://github.com/Marcowerjr/macOS-HP-Pavilion-15an051dx) |                                                              |                                                              |
| HP Pavilion 15 au028ur                          | [Link](https://github.com/Drovosek01/hackintosh_HP_Pavilion_15-au028ur_i5-6200U/blob/master/docs/ENG/README.md) |                                                              |                                                              |
| HP Pavilion 15 au067tx                          |                                                              |                                                              |                                                              |
| HP Pavilion15 AU157TX                           |                                                              |                                                              |                                                              |
| HP Pavilion15 au146TX                           | [Link](https://github.com/nabaonan/HP-Pavilion-au146tx-efi)  |                                                              |                                                              |
| HP Pavilion 15 au624tx                          | [Link](https://github.com/kumarayush2104/OC-Hackintosh)      |                                                              |                                                              |
| HP Pavillion 15 da0596                          | [Link](https://github.com/melkyfb/efi-hp-da0596)             |                                                              |                                                              |
| HP Pavilion 15G BR011TX                         | [Link](https://github.com/SahilSonar/hackintosh-hp-15g-br011tx) |                                                              |                                                              |
| HP Pavilion 15 cb008nt                          | [Link](https://github.com/dorukmacdo/Opencore-HP-Pavilion-15-cb008nt) |                                                              |                                                              |
| HP Pavilion 15-cc107nt                          | [Link](https://github.com/ufukynz/HP-Pavilion-15-CC107NT)    |                                                              |                                                              |
| HP Pavilion ce3034nl                            | [Link](https://github.com/Gaggu097/HP-pavillion-ce3034nl-EFI) |                                                              |                                                              |
| HP Pavillion ck069tx                            | [Link](https://github.com/Blizzard57/Hackintosh)             |                                                              |                                                              |
| HP Pavilion 15-cs0093ca                         |                                                              |                                                              |                                                              |
| HP Pavilion 15 cs1xxx                           | [Link](https://github.com/JaeSeoKim/HP-Pavilion-Laptop-15-cs1xxx-Hackintosh) |                                                              |                                                              |
| HP Pavilion 15-CS3005NT                         | [Link](https://github.com/hackintoshman/example-efi-for-HP-Pavilion-15-CS3005NT) |                                                              |                                                              |
| HP Pavilion 16 a000x                            | [Link](https://github.com/steve4655/EFI-for-HP-pavilion-gaming-16) |                                                              |                                                              |
| HP Pavilion 550                                 | [Link](https://github.com/Aster-the-Med-Stu/HP-Pavilion-550-Hackintosh) |                                                              |                                                              |
| Hp Spectre X360                                 | [Link](https://github.com/Just-maple/Hp-spectre-X360-hackintosh) |                                                              |                                                              |
| HP Spectre X360 15-bl112dx                      | [Link](https://github.com/WoadZS/HP-Spectre-X360-15-Hackintosh) |                                                              |                                                              |
| HP Spectre X360 13 late 2018                    | [Link](https://github.com/SeptemberHX/HP-Spectre-X360-13-late-2018-Hackintosh) |                                                              |                                                              |
| HP EliteDesk 800-G3-Mini                        | [Link](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W) | [Link](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W/blob/master/README.md) |                                                              |
| HP Zhan 66 AMD                                  | [Link](https://github.com/fangqiangfly/HP-ZHAN66-AMD-hackintosh) |                                                              | AMD Ryzen 7 3700U                                            |
| HP Zhan 66 Pro G1                               | [Link](https://github.com/A-Linz/Hackintosh-HP-Zhan-66-Pro-G1) [Link](https://github.com/RenAmamiya/HP-Zhan-66-Pro-G1) |                                                              |                                                              |
| HP Zhan 66 Pro 14 G5 | [Link](https://github.com/YangZhou91/hp-zhan66-g5-hackintosh) | | i5-1240P / Iris Xe 96EU / HP 8979 board / Tahoe 26.7.3 / internal SSD boot tested (public EFI still pending USB-boot test) |
| HP ZHAN 66 PRO 14 G2                            | [Link](https://github.com/peihexian/HP-ZHAN-66-Pro-14-G2)    |                                                              |                                                              |
| HP ZHAN99 zbook 15v g5                          | [Link](https://github.com/rote66/Hackintosh_HP_ZBOOK15VG5)   |                                                              |                                                              |
| HP ZHAN99 WorkStation G1                        | [Link](https://github.com/MacsedProtoss/hackintosh)          |                                                              |                                                              |
| HP-EliteDesk-800-G2-TWR | [Link](https://github.com/steveologic/HP-EliteDesk-800-G2-TWR-OpenCore) |  | OpenCore | i5-6500 |
| HP-S01-i7-10700-B460-Sonoma | [Link](https://github.com/licat233/HP-S01-i7-10700-B460-Sonoma-EFI) |  | OpenCore | i7-10700 | Intel UHD Graphics |
| zbookpowerg7 | [Link](https://github.com/MYunFeiYang/zbookpowerg7) |  | OpenCore |
| L8821C | [Link](https://github.com/arifianilhamnrr/opencore-infinix-bl51a5) |  | OpenCore | Ryzen 7 5825U |
| HP-ProDesk-600-G4-SFF-9500T | [Link](https://github.com/deku772/HP-ProDesk-600-G4-SFF-9500T-OpenCore) |  | OpenCore | i5-9500T |
| x360-15 | [Link](https://github.com/ElectricRamen1/HP-Envy-Hackintosh) |  |  |
| HP-ProDesk-400-G5-SFF | [Link](https://github.com/Sanqing678/HP-ProDesk-400-G5-SFF-Hackintosh) |  | OpenCore | i3-8100 | Intel UHD Graphics |
| HP-Elite-X2-1012-G2 | [Link](https://github.com/Sanqing678/HP-Elite-X2-1012-G2-Hackintosh) |  | OpenCore | i5-7200U | Intel HD Graphics |
| PANASONIC-CFLV8-1T | [Link](https://github.com/Sanqing678/PANASONIC-CFLV8-1T-Hackintosh) |  | OpenCore | i5-8365U | Intel UHD Graphics |
| Panasonic Let's Note CF-SV9 | [Link](https://github.com/BA4RQZ/Panasonic-CF-SV9-Hackintosh-EFI) [Link](https://github.com/Jerrytyhuang/panasonic-cfsv9-hackintosh) [Link](https://github.com/Audrey-cn/cf-sv9-hackintosh) | | Comet Lake-U62 / macOS Ventura 13.7.8 / CflCdClkFix.kext / cold-boot 675MHz HDMI + native VGA/CRT fix<br />Jerrytyhuang: Sequoia 15.8.3 / AX201 / offline installer<br />Audrey-cn: i5-10310U / Sonoma 14.7.7 + Sequoia 15.6 dual versions |
| Ideapad-330 for-Tahoe | [Link](https://github.com/lucmsilva651/Ideapad-330-Hackintosh-EFI-for-Tahoe) |  |  |
| ryzen-7-5700u | [Link](https://github.com/pietrovieira/hackintosh-ryzen-7-5700u-opencore-efi) |  | OpenCore | Ryzen 7 5700U | AMD Radeon Radeon Vega |
| HP-DV6 | [Link](https://github.com/hackintosh-user/HP-DV6-EFI) |  | OpenCore |
| Lenovo ThinkPad L14 | [Link](https://github.com/Lucas-Souza-Barbosa-da-Silva/ThinkPad-L14-Gen-1-AMD-Hackintosh-EFI) |  | OpenCore | Ryzen 5 PRO |
| OMEN 5 dc1010nr                             | [Link](https://github.com/hibobmaster/HP-15-dc1010nr-hackintosh) | [Link](https://blog.hibobmaster.com/hp-15-dc1010nr-hackintosh/) |                                                              |
| OMEN 4 i5-8300H GTX1050Ti                   | [Link](https://github.com/sunmousn/OMEN-by-HP-Laptop-15-dc0xxx) | [Link](https://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1832126) | 15-DC0xxx                                                    |
| OMEN 2                                      | [Link](https://github.com/Arecall/-Mac-os)                   |                                                              |                                                              |
| HPOMEN 2 15-ax015TX                       | [Link](https://github.com/a13134455667/HP-15-ax015TX-MAC10.15.4-OC-EFI) |                                                              | OpenCore 0.6.0 / Big Sur                                     |
| OMEN II Pro <br />HP OMEN 15-ax214TX     | [Link](https://github.com/ZGGSONG/HP-OMEN-15-ax214TX-Hackintosh) |                                                              |                                                              |
| OMEN 2 Pro HP OMEN 15-ax225TX               | [Link](https://github.com/Cruii/HP-OMEN-15-ax225TX) [Link](https://github.com/XStar-Dev/HP_OMEN-2Pro_Hackintosh)<br />[Link](https://github.com/sve1r/OMEN-By-HP-15-ax225TX-Hackintosh-EFI) |                                                              |                                                              |
| OMEN 2 Pro HP OMEN 15-ax218TX               | [Link](https://github.com/liyafe1997/hackintosh-hp-omen-15-2017-EFI) |                                                              | Based on Clover 5151, running macOS 13 Ventura<br>Downgrades to 10.15 or lower<br>Should cover most HP OMEN 2 Pro variants<br>(ax225TX/218TX/214TX etc.) |
| HPPavilion Gaming 3 (HP Pavilion 15-cb0xx)            | [Link](https://github.com/zty199/HP_Pavilion_15-cb073tx_Hackintosh) |                                                              | Hopefully kept maintained                                               |
| OMEN I (HP PAVILION Gaming NB 15-ak039TX) | [Link](https://github.com/lgs3137/PAVILION_Gaming_NB-macOS)  |                                                              | Everything works except the dGPU and Intel Wi-Fi, including HDMI video   |
| HP Pavillion Gaming Laptop 15-cx0xxx            | [Link](https://github.com/mechtifs/hackintosh-clover-hp-pavillion-15-cx0xxx) |                                                              | HPPavilion Gaming 4                                               |
| HP PAVILION Gaming NB 15-cx0172tx               | [Link](https://github.com/ExodazTH/Opencore-on-HP-Pavilion-Gaming-15-cx0172tx) [Link](https://github.com/ExodazTH/Hackintosh-on-HP-Pavilion-Gaming-15-cx0172tx) |                                                              | non-working:GPU (Nvidia 1050TI/GTX)/WiFi ( Intel® Wireless-AC 9560 802.11b/g/n/ac) |
| HPPavilion Gaming 5                                  | [Link](https://github.com/Tonymiugrey/Garden-by-miugrey) [Link](https://github.com/hibobmaster/HP-15-dc1010nr-hackintosh) |                                                              | Includes the PM981 patch                                            |
| HP Omen 15 DC                                   | [Link](https://github.com/kirainmoe/hp-omen15-dc-macos)      |                                                              | OMEN 4 GTX1060 144Hz; the iGPU is physically disabled, so only 10.13.6 can be installed |
| HP Omen 15 dc0003la                             | [Link](https://github.com/rocadavel/HPOmenDC0003LAHackintoshCatalinaOpenCore) |                                                              |                                                              |
| HP Elite X2 G4 tablet                             | [Link](https://github.com/lulujyc/EliteX2G4-OpenCore)        |                                                              |                                                              |
| HP collection                                          | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/HP) |                                                              |                                                              |
| HP-Pavilion-Gaming-15-cx0xxx | [Link](https://github.com/ititrica/HP-Pavilion-Gaming-15-cx0xxx-Hackintosh) |  | OpenCore | i5-8300H | NVIDIA GTX 1050 |
| HP ProBook 450 G7 | [Link](https://github.com/AntonioR-dev/HP-ProBook-450-G7-Hackintosh) | | i5-10210U / macOS Tahoe / OpenCore |
| HP 14-em0021la | [Link](https://github.com/HarveyYasuo/hp-14-em0021la-sequoia) | | Ryzen 5 7520U (Mendocino) / Radeon 610M / Sequoia 15.8.3 / OC 1.0.8 |
| HP Pavilion 15-eh3174nw | [Link](https://github.com/csoftware-arigpt/Hackintosh-HP-Pavilion-15-eh-3174nw) | | Ryzen 7 7730U (Barcelo-R) / Vega / Sequoia 15.8.2 |
| HP EliteBook 630 G9 Japan version | [Link](https://github.com/hchyhchyxh/HP-EliteBook-630-G9-Hackintosh) | | i5-1235U / UHD 4628 / OC 1.0.8 / Tahoe 26.7.3 / MacBookPro16,2 |
| HP EliteBook x360 1040 G7 | [Link](https://github.com/Starford06/HP-EliteBook-1040-G7-Hackintosh) | | Sonoma 14.8.9 / AX201 / AirDrop+Continuity / OC 1.0.8 |
| HP Zhan 66 Pro 14 G4 | [Link](https://github.com/lf-deng/HP-ZHAN66-G4-Hackintosh-Tahoe) | | i5-1135G7 / Iris Xe 8086:9A49 / WhateverXe 0.9.0 + WhateverXe Graphics 0.4.6 + eDP patch / Tahoe 26.7.4 / MacBookPro16,2 (washed-out internal display)|
| HP Pavilion x360 14-dh1xxx | [Link](https://github.com/dulithdivisekara/hp-pavilion-x360-14-dh1xxx-opencore-efi) | | i5-10210U / Ventura 13.7.8 / OC 1.0.8 / Ubuntu dual boot |
| HP Pavilion dv5-1170el | [Link](https://github.com/matti157/osx-snow-leopard-on-hp-DV5) | | Snow Leopard 10.6.8 / Intel 5100 Wi-Fi / JMicron SD / Clover legacy boot (installer occasionally crashes, reboot required) |
| Compaq Presario CQ42-160TU | [Link](https://github.com/bruhmeme1234/Compaq-Presario-CQ42-160TU-Hackintosh) | | i7 M 620 (Arrandale) / Iron Lake no Metal / 4+4GB DDR3 1066 / AR5B95 / ALC270 alcid=3 / RTL8103E / external VGA/HDMI unusable |
| HP 14 (Meteor Lake) | [Link](https://github.com/Sujith-datta/HP-14-Meteor-Lake-Hackintosh) | | Core Ultra 7 155H / Intel Arc iGPU / Tahoe 26.7.5 desktop reachable (no hardware acceleration, experimental log) |

### Huawei

| Model                 | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| HUAWEI MateBook D14 | [Link](https://github.com/HandsomeYDZ/HUAWEI-Matebook-D14-2020-Hackintosh-EFI) |  | OpenCore | i7-10510U |
| HUAWEI MateBook D14 2024 | [Link](https://github.com/threefours/Hackintosh-Huawei-MateBook-D14-2024-Tahoe) | | i5-13420H / UHD A7A8 / AX201 / SN6140 audio / Tahoe 26.7.1 / OC 1.0.8 |
| HUAWEI MateBook 14 2019 | [Link](https://github.com/withxat/Matebook-14-2019-Hackintosh) | | OpenCore |
| HUAWEI MateBook D15 (2020) | [Link](https://github.com/1769588795/huawei-matebook-d15-hackintosh-tahoe-efi) | | i5-10210U / Comet Lake / Tahoe |
| HUAWEI MateBook D16 | [Link](https://github.com/akiffurkan/Huawei-MateBook-D16-Hackintosh-Guide) [Link](https://github.com/0DNANCY/MateBook-D16-Hackintosh) | | i9-13900H / Raptor Lake |
| HUAWEI MateBook D16 2024 | [Link](https://github.com/HayaraLV/Huawei-MateBook-D16-2024-Hackintosh) | | i5-13420H / UHD 48EU / AX211 / Conexant+Intel SST audio / Tahoe 26.7.1 / OC 1.0.8 / MacBookPro16,2 |
| HUAWEI MateBook D16 2024 (MCLF-XX) | [Link](https://github.com/simplemusic-repo/Hackintosh---Matebook-D16-2024) [Link](https://github.com/alessandroamodei90-code/Hackintosh-Tahoe-Matebook-D16-2024) [Link](https://github.com/Miemdert/hackintosh-Huawei-MateBook-D16-2024) [Link](https://github.com/alessandroamodei90-code/PercentualeReale) [Link](https://github.com/alessandroamodei90-code/SogliaBatteria) | | i5-12450H / UHD 46A3 spoofed as 9A49 / NootedGreen real Metal / Tahoe 26.7.1 (only this version) / 16GB onboard LPDDR5 |
| MateStation B520 | [Link](https://github.com/Sanqing678/Huawei-MateStation-B520-Hackintosh) |  | OpenCore | i7-10700 | AMD Radeon RX 6750 |
| Huawei Matebook X Pro 2020 | [Link](https://github.com/RepoWeaver/MateBook-X-Pro-2020-OpenCore) |                                                              |                                                              |
| Huawei Matebook X Pro 2019 | [Link](https://github.com/laozhiang/MateBook_X_Pro_2019-Hackintosh) | [Link](https://github.com/laozhiang/MateBook_X_Pro_2019-Hackintosh) | Huawei Matebook X Pro 2019                                     |
| Huawei Matebook X Pro      | [Link](https://github.com/gnodipac886/MatebookXPro-hackintosh) [Link](https://github.com/profzei/Matebook-X-Pro-2018) | [Link](https://github.com/gnodipac886/MatebookXPro-hackintosh/blob/master/README-CN.md) | Huawei Matebook X Pro 2018                                     |
| Huawei Matebook X          | [Link](https://github.com/4323770/Hackintosh-For-Matebook-X) |                                                              |                                                              |
| Huawei Matebook 13         | [Link](https://github.com/Edoardo001/Matebook-13-Hackintosh) [Link](https://github.com/ske1996/matebook-13-2019-oc-efi) |                                                              |                                                              |
| Huawei Matebook 14         | [Link](https://github.com/frezs/MateBook14-Hackintosh)       |                                                              |                                                              |
| Huawei Matebook D          | [Link](https://github.com/MOJUNSHOU/MateBooK-D) [Link](https://github.com/Zero-zer0/Matebook_D_2018_Hackintosh_OpenCore) |                                                              | Huawei MateBook D2018 i5-8250U 15.6"<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Huawei Matebook D14 AMD (2020) | [Link](https://github.com/herrnst/HuaweiMatebookD14AMD-OpenCore) | | AMD Ryzen 5 3500U |
| Honor Magicbook           | [Link](https://github.com/hjmmc/Honor-Magicbook) [Link](https://github.com/buseQ/magicbook-hackintosh-opencore-i7-8550u) | [Link](https://github.com/hjmmc/Honor-Magicbook/blob/master/README_CN.md) | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Honor Magicbook-Pro-16.1  | [Link](https://github.com/GatesYang/Magicbook-Pro-16.1-Hackintosh) |                                                              |                                                              |
| Huawei MateBook 14 2020 | [Link](https://github.com/Zero-zer0/Matebook_13_14_2020_Hackintosh_OpenCore) |                                                              | Huawei MateBook 13 / 14 2020 10th-gen, universal                         |
| Honor Magicbook Pro 2020 R7-4800H| [Link](https://github.com/Pinghigh/Magicbook-Pro-2020-R7-4800H-Hackintosh) |                                                              | Honor Magicbook Pro 2020 R7-4800H (aka. HLYL-WXX9)   |
| Huawei MateBook E 2022 (DRC-WXX) | [Link](https://github.com/Huajidows/DRC-WXX-Hackintosh) [Link](https://github.com/czx666d/HUAWEI-MateBook-E-2022-Hackintosh) | | i5-1130G7 / Iris Xe 9A40 / Tahoe 26.7.3 / dual MIPI DSI OLED + external 2K120 HBR3 |
| Huawei MateBook E 2023 (DRR-WXX) | [Link](https://github.com/yuanshuai2017/Huawei-MateBook-E-2023-Hackintosh) | | i7-1260U / Iris Xe 46AA / 16GB 5200MHz / 12.6" 2560×1600 MIPI DSI OLED / WhateverXe 0.8.7 + AMFIAnchor 0.1.2 / ForbiddenItlwm / S0ixStandby 0.10.14 / MateBookE2023Fix 1.8.6 and other custom kexts / OC 1.0.8 / Tahoe 26.7.1 (25G241) / MacBookPro16,2 |
| Huawei MateBook 14 2024 (FLMH-XX) | [Link](https://github.com/blackrion/hackintosh-matebook14-tahoe) | | Core Ultra 5 125H / Arc Xe-LPG 7D55 / 288
| Huawei MateBook 14 2024 (FLMH-XX) | [Link](https://github.com/blackrion/hackintosh-matebook14-tahoe) [Link](https://github.com/blackrion/matebook-hackintosh) | | Core Ultra 5 125H / Arc Xe-LPG 7D55 / 2880x1920 OLED / Tahoe 26.7.3 dual boot |
| Huawei MateBook 14s 2023 (i9-13900H) | [Link](https://github.com/yhao1029/MateBook14s-Hackintosh) | | i9-13900H / Iris Xe A7A0 / AX211 / Tahoe 26.7.3 / S0i2 sleep |
| Huawei MateBook 16s 2023 (CurieG) | [Link](https://github.com/guojunwh/Huawei-MateBook-16s-2023-Hackintosh) | | i9-13900H / Iris Xe A7A0 / S0ix DC9 standby / Tahoe 26.7.3 |
| Huawei MateBook X Pro 2021 (MACHD-WFE9Q) | [Link](https://github.com/MoeOxygen/MACHD-WFE9Q-Sequoia) | | i7-1165G7 / Iris Xe 96EU / Sequoia 15.8.3 / OC 1.0.9 |
| Honor MagicBook Art 14 2025 | [Link](https://github.com/change-48/HONOR-MagicBook-Art-14-2025-Hackintosh) | | Ultra 7 255H / Arc 140T / 3120x2080 OLED / SMBIOS MacBookPro16,2 / Tahoe 26.7.3 |
| Honor MagicBook Pro 14 2026 | [Link](https://github.com/LeiShens1/HONOR-MagicBook-Pro14-2026-Hackintosh) | | Core Ultra 5 338H / Sequoia 15.8.3 |
| Honor MagicBook Pro 14 2025 (FMB-P) | [Link](https://github.com/ChinaBingJiang/HONOR-MagicBook-Pro-14-2025-Hackintosh) | | Core Ultra 5 225H / Arc 130T / 3120×2080 OLED 120Hz / Tahoe 26.7.5 / OC 1.0.8 / MacBookPro16,2 |

### Lenovo

| Model                           | Repository                                                     | Guide                                                     | Notes                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Lenovo XiaoXin Pro 16 IHU 2021 (82L9) | [Link](https://github.com/iUrsa/OC-EFI-for-XiaoXin-Pro-16IHU-2021) | | i5-11300H / Iris Xe 9A49 / WhateverXe 0.8.6 / ALC257 / AX201 / OC 1.0.8 / MacBookPro16,2 |
| I2000 | [Link](https://github.com/runofftheearth/lenovo-xiaoxinI2000-hackintosh-Catalina) |  | i7-5500U |
| i510210u | [Link](https://github.com/unknxwnwxrld/Thinkpad-e15-i510210u-hackintosh) |  | i510210u |
| Lenovo B50-80 80EW | [Link](https://github.com/moneaalhad/LenovoB50.80_Hackintosh) |  |  |
| Lenovo Lecoo Pro 14 2025 (N155A) | [Link](https://github.com/iicto/Lecoo-N155A-2025-AMD-Hackintosh) | | AMD Ryzen 7 H 255 / Radeon 780M / macOS Tahoe 26.6.2 / OC 1.0.8 |
| Lenovo ThinkPad B490 | [Link](https://github.com/sardax40-debug/Lenovo-B490-Hackintosh-Sonoma-NWL) | | Sonoma / Wi-Fi whitelist removal |
| Lenovo IdeaPad 3 15ITL6 | [Link](https://github.com/mor3a/Lenovo-IdeaPad-3-15ITL6-Hackintosh-EFI) | | i5-1135G7 / WhateverXe 0.8.3 / ForbiddenItlwm / Tahoe 26.7.1 |
| Lenovo 82NC | [Link](https://github.com/ayuanStear/Lenovo-82NC-Hackintosh) | | i5-11320H / Sequoia 15 / OC 1.0.8 / 16GB / PC711 NVMe |
| Lenovo XiaoXin Pro 14 AHP9 | [Link](https://github.com/YYY887/Lenovo-Xiaoxin-Pro14-AHP9-Hackintosh) | | Ryzen 7 8745H / Radeon 780M / Tahoe 26.7.2 / OC |
| Lenovo XiaoXin Pro 16 IAH7 (82SK) | [Link](https://github.com/mjia948-boop/Lenovo-82SK-Hackintosh) | | i9-12900H / Iris Xe / WhateverXe fix patches + CPU frequency plugin |
| Lenovo XiaoXin 16 Pro GT 2025 | [Link](https://github.com/zzask77/xiaoxin16pro-gt-2025-hackintosh-macos-tahoe) | | Core Ultra 5 225H / Tahoe 26.7.4 / CPUFriend |
| Lenovo ZHAOYANG E43A | [Link](https://github.com/Emilelu/Hackintosh-EFI-Lenovo-ZHAOYANG-E43A) | | Core 2 Duo T4500 / GT218 / OpenDuet + OC 1.0.8 / Lion-El Capitan multi-boot |
| Lenovo ThinkBook 14 G7+ IAH (21TK) | [Link](https://github.com/Fromnowon/ThinkBook-14-G7-IAH-Hackintosh) | | Ultra 9 285H / Arc 140T / 3072×1920 120Hz / Tahoe (source-based stack, no prebuilt EFI) |
| Lenovo ThinkBook 14 G7+ IAH (Core Ultra 5 225H) | [Link](https://github.com/SorasakiHinaHusband/ThinkBook-14-G7-IAH-225H-Hackintosh) | | Core Ultra 5 225H / Arc 130T / 3K 120Hz / Tahoe 26.0 / OC 1.0.8 (WTLIntelGfx XeGfx+XeMTLDriver, SMBIOS scrubbed) |
| Lenovo ThinkBook 16 G8 IRL (21SH) | [Link](https://github.com/ayushshukla8920/ThinkBook-16-G8-IRL-Hackintosh) | | Core 5 210H / Xe A7AB / Intel CNVi 51F1 / ALC257 layout 11 / WhateverXe + WhateverXe Graphics / AirportItlwm 2.4.0-alpha / Sequoia 15.8.4 / MacBookPro16,2 |
| Lenovo ThinkBook 14 G4 +IAP (21A0) | [Link](https://github.com/Orange-11126/ThinkBook-14-G4-IAP-Hackintosh-EFI) | | i5-1235U Alder Lake / Iris Xe / WhateverXe + AppleALC + SimpleHDA / MT7921 AirportMtkWlan / OC / MacBookPro16,2 (SMBIOS cleared, USB map and SSDT customized for this model) |
| Lenovo ThinkBook 14 G6 IRL (21KG) | [Link](https://github.com/yeyoudev/ThinkBook14-G6-IRL-Hackintosh-Tahoe) | | i5-13500H / Iris Xe A7A0 1536MB (Metal 2) / RTL8852BE (AirPort_RTW89 0.8.0) / ALC257 SimpleHDA shdaid=101 / WhateverXe 0.9.0 + AMFIAnchor 0.1.2 / OC 1.0.8 / Tahoe 26.7.4 / MacBookPro16,2 |
| Lenovo ThinkBook 14+ 2025 Ryzen Edition (21VR) | [Link](https://github.com/lcy0828/ThinkBook-14p-2025-Ryzen-Hackintosh-EFI) | | Ryzen 7 H 255 / Radeon 780M / 3072×1920 120Hz / Tahoe 26.7.4 / OC 1.0.8 (dual-screen 120Hz, config.plist sanitized) |
| Lenovo ThinkBook 16p Gen 6 ADR (21U1) | [Link](https://github.com/Haakka/ThinkBook-16p-Gen6-Hackintosh-EFI) | | Ryzen 9 9955HX + RTX 5060 (NullMoth Metal 3) / MT7925 WTLWireless 0.15.5 / ALC287 layout 18 / ThinkBookFan.kext + ThinkBookControl / Sequoia 15.8.3 / MacPro7,1 |
| Lenovo IdeaPad L340-15API | [Link](https://github.com/BlackPantherSL/Lenovo-Ideapad-L340-Ryzen-7-Hackintosh-OpenCore-EFI) | | Ryzen 7 3700U / Vega 10 (NootedRed) / Sonoma |
| Lenovo IdeaPad Gaming 3i 15IMH05 (82CG) | [Link](https://github.com/thallesgsrv/Lenovo-IdeaPad-Gaming-3i-Hackintosh) | | OC 1.0.8 / Ventura + Sonoma (experimental) |
| ThinkPad X1 Carbon Gen 9 (2021, 20XWA004CD) | [Link](https://github.com/MaoRM93/ThinkPad-X1Carbon-Gen9-2021-HackintoshEFI) [Link](https://github.com/kreitab2812/ThinkPad-X1-Carbon-Gen9-Hackintosh) | | i7-1165G7 / 4K eDP / AX201 / ForbiddenItlwm AirDrop / Tahoe 26.7.3 |
| ThinkPad X1 Carbon Gen 11 (Raptor Lake-U) | [Link](https://github.com/dssoftx/Hackintosh-X1Carbon-G11-IrisXe-Tahoe) | | i7-1355U / Iris Xe Metal / Tahoe 26.7.1 |
| Lenovo Y7000P IRH8 (82YA) | [Link](https://github.com/GoAlvin/Lenovo-Y7000P-IRH8-Tahoe-EFI) [Link](https://github.com/lishan85/legion-y7000p-irh8-macos-tahoe) | | i7-13700H + RTX 4060 / Metal 4 / Tahoe (experimental) |
| Lenovo LOQ 15IAX9 (83GS) | [Link](https://github.com/NumanLUAU/LOQ-15IAX9-Hackintosh) [Link](https://github.com/peter14l/Lenovo-LOQ-15IRX9-OpenCore-EFI) [Link](https://github.com/hpahm/loq-15iax9-hackintosh) [Link](https://github.com/qivarnq3g/lenovo-loq-15iax9-hackintosh) | | i5-12450HX + RTX 2050 / Tahoe + Sequoia / OC 1.0.8 |
| Lenovo Flex 15                     | [Link](https://github.com/aytic/Lenovo-Flex-15-Hackintosh)   | [Link](https://github.com/aytic/Lenovo-Flex-15-Hackintosh/blob/master/README.md) | Lenovo Flex 15                                               |
| Lenovo Ideapad S145-15IWL          | [Link](https://github.com/boffik/LenovoS145-15IWL_OpenCore) [Link](https://github.com/Ninjacornix/Lenovo-S145-15IWL-Big-sur-OC-EFI) |                                                              |                                                              |
| Lenovo Ideapad S540 | [Link](https://github.com/ConradZn/Lenovo-Ideapad-S540-OpenCore-EFI) |  | OpenCore |
| lenovo ideapad slim | [Link](https://github.com/vivaloscarpinchos2001-jpg/EFI-HACKINTOSH-LENOVOIDEAPADSLIM3-15ABR8-RYZEN-7-5825U-works-with-sonoma-sequoia-and-more-not-tahoe-) |  | ryzen 7 5825U |
| Lenovo ideapad 3 14iil05           | [Link](https://github.com/DagerDW/Lenovo-ideapad-3-14iil05-Hackintosh) |                                                              | i5-1035G4 Ice Lake-U                                         |
| Lenovo V15 G3 IAP | [Link](https://github.com/mjeq1/hackintosh-lenovo-v15-g3-iap) | | i5-1235U / Iris Xe 1536MB (WhateverXe) / Tahoe 26.7.5 / OC (setup notes, EFI in repo attachments) |
| Lenovo IdeaPad 3 15ALC6 | [Link](https://github.com/mariolandossa/hackintosh_EFI) | | AMD Ryzen 7 5700U |
| Lenovo IdeaPad 3 Gaming 15ACH6 | [Link](https://github.com/GitNell/Lenovo-IdeaPad-3-15ACH6-Hackintosh) | | AMD Ryzen / Tahoe |
| Lenovo IdeaPad 3 15IIL05 (81WE) | [Link](https://github.com/emiliano-webpages-bit/lenovo-ideapad-3-15iil05-hackintosh-tahoe) | | i7-1065G7 / Iris Plus G7 / ALC230 / AX201 ForbiddenItlwm / Tahoe 26.7.4 (SIP fully on, cursor-fix + camera fix) |
| Lenovo Legion R7000 2020 / Legion 5 15ARH05 | [Link](https://github.com/Emilelu/Hackintosh-EFI-Lenovo-Legion-R7000-2020-Legion5-15ARH05-Ryzen-7-4800H) [Link](https://github.com/Emilelu/Hackintosh-EFI-Legion5-15ARH05-R7000-2020) | | Ryzen 7 4800H / GTX 1650 dGPU-only (Sequoia + Tahoe, OC 1.0.9 dev, ForbiddenItlwm AWDL) |
| Lenovo IdeaPad Flex 5 14ITL05 | [Link](https://github.com/nerdjb/lenovo-flex5-14itl05-tahoe) [Link](https://github.com/nerdjb/opencore-flex5-14itl05) [Link](https://github.com/nerdjb/lenovo-flex5-hackintosh) | | i5-1135G7 / Iris Xe 80EU / Tahoe |
| Lenovo Yoga 920 (80Y7) | [Link](https://github.com/isaacmateosv/OpenCoreTahoe26.7.3Lenovo80y7) | | Tahoe 26.7.3 / touchscreen / auto-rotate |
| Lenovo Yoga 14s 2021 AMD | [Link](https://github.com/iicto/Lenovo-Yoga-14s-2021-AMD-Hackintosh) | | Ryzen 7 4800H / Sequoia enhancement kit |
| Lenovo Yoga Pro 14s IRH8 (82Y7) | [Link](https://github.com/Lanye-z/Yoga-Pro-14s-IRH8-Hackintosh) | | i9-13900H / Iris Xe (WhateverXe) / Tahoe |
| Lenovo IdeaPad 100-15IBY | [Link](https://github.com/BugsMover/Hackintosh_IdeaPad-100-15IBY) | |  |
| Lenovo IdeaPad 300-15ISK           | [Link](https://github.com/reaink/lenovo-ideapad-300-15isk-hackintosh)         | [Link](https://github.com/reaink/lenovo-ideapad-300-15isk-hackintosh) |                                                              |
| Lenovo Ideapad 310-14IKB           | [Link](https://github.com/29satnam/LenovoHackintosh)         | [Link](https://github.com/29satnam/LenovoHackintosh/blob/master/README.md) |                                                              |
| Lenovo Ideapad 320-14IKB           | [Link](https://github.com/Ab2774/Lenovo-IdeaPad-320-14-IKB-Hackintosh)         | [Link](https://github.com/Ab2774/Lenovo-IdeaPad-320-14-IKB-Hackintosh/blob/master/README.md) |                                                              |
| Lenovo Ideapad 330-15ICH           | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/LENOVO/Lenovo%20ideapad%20330-15ICH%20-%20i5%208300H%20-%20GTX%201050) |                                                              |                                                              |
| Lenovo Ideapad 330-15IKB | [Link](https://github.com/AleIonica-txt/ideapad-330-hackintosh) | | i7-8550U / UHD 620 / QCA9377 original card works / Sonoma 14.8.10 / OC 1.0.8 |
| Lenovo Ideapad 320-15ISK           | [Link](https://github.com/gajjartejas/Lenovo-Ideapad-320-15ISK-Laptop-Hackintosh) |                                                              |                                                              |
| Lenovo IdeaPad 320S 14IKB          | [Link](https://github.com/quocanh1204/EFI-320s)              |                                                              |                                                              |
| Lenovo IdeaPad 320-14 IKB | [Link](https://github.com/Budhycc/Lenovo-IdeaPad-320-14-IKB-Hackintosh) | | i7-7567U (Kaby Lake) / HD 620 (WhateverGreen + device-id spoof) / Ventura (dual-boot) |
| Lenovo Ideapad 320-14ISK           | [Link](https://github.com/dickymuliafiqri/Lenovo-Ideapad-320-14ISK-Hackintosh) |                                                              |                                                              |
| Lenovo Ideapad 330s-14IKB          | [Link](https://github.com/chrisru26/LenovoIdeapad330s-14ikb-Hackintosh) |                                                              |                                                              |
| Lenovo Ideapad S340                | [Link](https://github.com/4mitabh/Ideapad_S340) [Link](https://github.com/IvanAleksandrov94/Lenovo-s340-Big-Sur-OpenCore-i5-8265u) |                                                              |                                                              |
| Lenovo Ideapad s340 14api | [Link](https://github.com/ho1yspirt/ideapad-s340-14api-hackintosh) | | AMD  Ryzen 5 3500U |
| Lenovo Ideapad 510-15IKB           | [Link](https://github.com/trgcyln/Lenovo-Hackintosh)         |                                                              |                                                              |
| Lenovo Ideapad S540 14IWL          | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Laptop%20/LENOVO/Ideapad%20S540%2014IWL) |                                                              |                                                              |
| Lenovo Ideapad 700-15ISK           | [Link](https://github.com/athlonreg/Lenovo-XiaoXin700-15ISK) | [Link](https://github.com/athlonreg/Lenovo-XiaoXin700-15ISK/blob/master/README.md) | Lenovo-XiaoXin700-15ISK                                      |
| Lenovo Ideapad 720s 13IKB          | [Link](https://github.com/xiaominglei001/ideapad-720s-13IKB) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Lenovo IdeaPad Gaming 3i           | [Link](https://github.com/dragons3232/Lenovo-gaming-3-10750h-hackintosh-EFI) |                                                              | i7-10750h                                                    |
| Lenovo IdeaPad Flex 3-1580         |                                                              |                                                              |                                                              |
| Lenovo Ideapad Flex 5 14IIL05 | [Link](https://github.com/Micael106/Lenovo-Ideapad-Flex-5-14IIL05) | | |
| Lenovo G40-70M                     | [Link](https://github.com/jinmu333/Lenovo_G40_70M_EFI)       |                                                              |                                                              |
| Lenovo G40-80                      | [Link](https://github.com/lucasrobaert/efi-lenovo-g40-80-big-sur) |                                                              |                                                              |
| Lenovo G400                        | [Link](https://github.com/autersu/Lenovo_G400_EFI)           |                                                              |                                                              |
| Lenovo G480                        |                                                              |                                                              |                                                              |
| Lenovo G50-80                      | [Link](https://github.com/upupming/Lenovo-G50-80-Clover)     |                                                              |                                                              |
| Lenovo G510                        | [Link](https://github.com/Z39/G510-OS-X-Clover-Hotpatch)     |                                                              | Thanks: [39 jun xiaobing zhang](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo G580 | [Link](https://github.com/TECHNIKVERBOT/Lenovo-G580-OpenCore) | |  |
| Lenovo-ThinkBook-15-IIL | [Link](https://github.com/mumingluan/Lenovo-ThinkBook-15-IIL-OpenCore) |  | OpenCore |
| Lenovo ThinkPad E14 | [Link](https://github.com/5T33Z0/Lenovo-ThinkPad-E14-Gen-5-AMD-OpenCore) |  | OpenCore |
| thinkpad-t420s | [Link](https://github.com/tylerbnobleday-cmyk/thinkpad-t420s-opencore-efi) |  | OpenCore |
| ThinkCentre M900z | [Link](https://github.com/Radion-MacOS/LENOVO-M900Z-EFI-FOR-CATALINA) |  | OpenCore |
| Lenovo T470S | [Link](https://github.com/Seeker-65/Thinkpad-T470S-OpenCore) |  | OpenCore |
| thinkpad-p43s | [Link](https://github.com/bloomdevelop/thinkpad-p43s-macos) |  | OpenCore |
| lenovo-thinkpad-c13-yoga-chromebook | [Link](https://github.com/bons027/efi-lenovo-thinkpad-c13-yoga-chromebook-hackintosh) |  | OpenCore |
| Lenovo-M73 | [Link](https://github.com/Yuuki2026/Lenovo-M73-Hackintosh-EFI) |  | i3-4170 |
| ThinkCentre M920 | [Link](https://github.com/Sanqing678/Lenovo-ThinkCentre-M920-Hackintosh) |  | OpenCore |
| Thinkpad L570 | [Link](https://github.com/mati4693/thinkpad_L570_hackintosh) |  | OpenCore |
| Thinkpad X1 | [Link](https://github.com/Eridani075/thinkpad-x1c6-hackintosh-efi) |  |  |
| Thinkpad-t460s Sonoma | [Link](https://github.com/Asadexto/Thinkpad-t460s-hackintosh-Sonoma-EFI) |  |  |
| Lenovo ThinkPad X280 | [Link](https://github.com/Sanqing678/Lenovo-ThinkPad-X280-Hackintosh) [Link](https://github.com/91nedlawnavi/ThinkPad-X280-Hackintosh) |  | OpenCore |
| Lenovo-ThinkBook14IML | [Link](https://github.com/Karthik-kannekanti/Lenovo-ThinkBook14IML-EFI) |  | OpenCore |
| ThinkCentre M710q | [Link](https://github.com/Sanqing678/Lenovo-ThinkCentre-M710q-Hackintosh) |  | OpenCore |
| ThinkPad-P53 Sequoia | [Link](https://github.com/cucu-labs/ThinkPad-P53-Hackintosh-Sequoia-EFI) |  | OpenCore |
| Lenovo-Xiaoxin-Pro-13-2019 | [Link](https://github.com/2909177248-crypto/Lenovo-Xiaoxin-Pro-13-2019-Hackintosh-EFI) |  | OpenCore |
| Thinkcentre M910X | [Link](https://github.com/xiaoran007/Thinkcentre-M910X-Hackintosh-OC-EFI) |  | OpenCore |
| my T470s | [Link](https://github.com/userminer2/Thinkpad-T470s-Tahoe-OpenCore-EFI) |  | OpenCore |
| ThinkPad_L14_gen2a-5850u | [Link](https://github.com/hzyj377/EFI-ThinkPad_L14_gen2a-5850u-hackintosh) |  |  |
| LENOVO-IDEAPAD-SLIM-3-15ABR8-ryzen-7-DONT-USE-THIS- | [Link](https://github.com/vivaloscarpinchos2001-jpg/EFI-HACKINTOSH-LENOVO-IDEAPAD-SLIM-3-15ABR8-ryzen-7-DONT-USE-THIS-) |  |  |
| Lenovo IdeaPad Slim 3 15APR10 | [Link](https://github.com/ivan-32682/Lenovo_Ideapad_Slim_3_15APR10_Ryzen_7_7735HS_Hackintosh) | | Ryzen 7 7735HS / Radeon 680M / Sequoia 15.8 / MacBookPro16,3 |
| Lenovo-Xiaoxin-14IWL | [Link](https://github.com/QQXB-C/Lenovo-Xiaoxin-14IWL-Hackintosh) |  | OpenCore |
| Lenovo flex3-1470/i5 5200u-hd5500    | [Link](https://github.com/xl120022/FLEX-3-1470-Mac-10.15.3-efi) |                                                              |                                                              |
| Thinkpad E14 Gen 1 | [Link](https://github.com/AniKulkarn/Hackintosh-ThinkPad-E14) | | |
| ThinkPad E14 Gen2 AMD | [Link](https://github.com/mgjuc/ThinkPad-E14-Gen2-Hackintosh) | | |
| ThinkPad E14 Gen2 Intel (i3-1115G4) | [Link](https://github.com/Shalinijha1/thinkpad-e14-gen2-hackintosh) | | i3-1115G4 / UHD 48EU / Sequoia 15.8 dual-boot (internal EFI boot) |
| ThinkPad E40                       | [Link](https://github.com/mendax1234/ThinkPadE40-Clover-EFI) | [Link](http://bbs.pcbeta.com/viewthread-1851317-1-1.html)    | ThinkPad E40                                                 |
| Lenovo Zhaoyang E49                    | [Link](https://github.com/pangdahaiNo1/lenovo-E49-macos-efi) |                                                              |                                                              |
| ThinkPad E440                      | [Link](https://github.com/ZzMark/Thinkpad-E440-Hackintosh)   |                                                              |                                                              |
| ThinkPad E450C                     | [Link](https://github.com/zhangxuan1340/Hackintosh_E450C)    |                                                              |                                                              |
| ThinkPad E470                      | [Link (Clover)](https://github.com/y010204025/E470-clover) [Link (OC)](https://github.com/ihwf/Lenovo_ThinkPad_E470_Hackintosh)            |                                                              |                                                              |
| ThinkPad E480                      | [Link](https://github.com/aliyoge/Hackintosh-ThinkPad-E480) [Link](https://github.com/SukkaW/ThinkPad-E480-Hackintosh) [Link](https://github.com/Simplyph0/ThinkPad-E480-Hackintosh) | [Link](https://github.com/aliyoge/Hackintosh-ThinkPad-E480/blob/master/README.md) |                                                              |
| ThinkPad E490                      | [Link](https://github.com/dievdmitry/Thinkpad-E490-hackintosh) |                                                              |                                                              |
| ThinkPad E490s | [Link](https://github.com/KrauseKurt/e490s-opencore-hackintosh) | | |
| Thinkpad E495 | [Link](https://github.com/EraserCN/ThinkPad-E495-Hackintosh) | | |
| Thinkpad E595 | [Link](https://github.com/EraserCN/ThinkPad-E595-Hackintosh) | | |
| ThinkPad E540                      | [Link](https://github.com/wwbhl/E540)                        |                                                              |                                                              |
| ThinkPad E550                      | [Link](https://github.com/the-braveknight/Lenovo-ThinkPad-E550-DSDT-Patch) | [Link](https://www.tonymacx86.com/threads/guide-lenovo-thinkpad-e550-haswell-using-clover-uefi-10-11.214675/) | E550 4th-gen CPU                                                |
| ThinkPad E560                      | [Link](https://github.com/rsdev69/Lenovo-E560-Clover)        | [Link](https://www.tonymacx86.com/threads/stable-lenovo-e560-full-work.248842/) |                                                              |
| ThinkPad E570                      | [Link](https://github.com/SysConKonn/E570-Hackintosh)        | [Link](https://www.tonymacx86.com/threads/stable-lenovo-e560-full-work.248842/) |                                                              |
| Lenovo ThinkPad L14 Gen1 | [Link](https://github.com/soft98-top/Lenovo-ThinkPad-L14-Gen1-i7-10510u-Hackintosh) |  | |
| ThinkPad L430                      | [Link](https://github.com/yaza-putu/lenovo-thinkpad-l430)  [Link](https://github.com/FanFan177/efi-lenovo-l430--monterey)   |                                                              |                                                              |
| ThinkPad L440                      |                                                              |                                                              |                                                              |
| ThinkPad L470                      | [Link](https://github.com/SquarePeace/ThinkPadL470-OpenCoreEFI) [Link](https://github.com/SquarePeace/ThinkPadL470-OpenCoreEFI/blob/master/README.md) | |
| ThinkPad L480 | [Link](https://github.com/numancli/thinkpad-l480-hackintosh) | | i5-8250U / UHD 620 / OC 1.0.8 | |
| ThinkPad L490                      | [Link](https://github.com/twislyn/Hackintosh-ThinkPad-L490) [Link](https://github.com/Budhycc/Thinkpad-L490-intel-core-i5-8265u-hackintosh) | [Link](https://github.com/twislyn/Hackintosh-ThinkPad-L490/blob/master/README.md) |                                                              |
| Lenovo miix 520                    | [Link](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) |                                                              |                                                              |
| Lenovo Rescuer R720-15IKBN         | [Link](https://github.com/happylzyy/Hackintosh-Lenovo-R720)  |                                                              |                                                              |
| Lenovo Thinkpad P1 Gen1 | [Link](https://github.com/p455555555/Thinkpad-P1-EFI) | | |
| ThinkPad P51                       | [Link](https://github.com/MirkoCovizzi/thinkpad-p51-hackintosh) | [Link](https://github.com/MirkoCovizzi/thinkpad-p51-hackintosh/blob/master/README.md) | Thinkpad P51                                                 |
| ThinkPad P52 | [Link](https://github.com/liuyishengalan/ThinkPad-P52-Hackintosh-10.14.X-) [Link](https://github.com/liuyishengalan/ThinkPad-P52-P53-P72-P73-Hackintosh-10.15.x) | | Link 2 = P52-P53-P72-P73<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| ThinkPad P15V Gen1                | [Link](https://github.com/ivan19871002/Thinkpad-P15V-Gen1-Hackintosh) |                                                              |                                                              |
| Legion R720                        | [Link](https://github.com/Licoded/R720-15IKBN-EFI) [Link](https://github.com/chiasong/Lenovo-R720-Y520-Hackintosh-EFI)           |                                                              |                                                              |
| Yao 7000                            | [Link](https://github.com/839891627/Lenovo_RUI7000_Hackintosh) |                                                              | Lenovo 80WB laptop                                         |
| ThinkPad S1 2017                   | [Link](https://github.com/bugprogrammer/hackintosh/tree/ThinkPad-S1-2017) |                                                              | ThinkPad S1 2017                                             |
| ThinkPad S1 2018                   | [Link](https://github.com/bugprogrammer/hackintosh/tree/ThinkPad-S1-2018) |                                                              | ThinkPad S1 2018                                             |
| Thinkpad T14 | [Link](https://github.com/nguyenminhhao9988/EFI-thinkpad-T14-gen-2-AMD) | | AMD Ryzen 7 5850U |
| ThinkPad T420 series                 | [Link](https://github.com/tluck/Lenovo-T420-Clover)          | [Link](https://www.insanelymac.com/forum/topic/285678-lenovo-thinkpad-t420-with-uefi-only/?page=20&tab=comments#comment-1952283) | Covers T420, T420s, T520, X220/X220,<br />modifiable to support up to 10.14.x |
| ThinkPad T430                      | [Link](https://github.com/hai666l/T430-EFI)                  |                                                              |                                                              |
| ThinkPad T430s                     | [Link](https://github.com/hunga1ok/hackintosh-t430si7vga-clover-config) [Link](https://github.com/Xiaoheixu/Thinkpad-T430-s-OpenCorteBootloader) |                                                              |                                                              |
| ThinkPad T440s                     |                                                              |                                                              |                                                              |
| ThinkPad T440p                     | [Link](https://github.com/evy0311/t440p) [Link](https://github.com/jloisel/t440p)<br /> [Link](https://github.com/notthebee/t440p-hackintosh) [Link](https://github.com/VinylNerd/ThinkPad-T440P-OpenCore) | [Link](https://github.com/evy0311/t440p/blob/master/README.md) |                                                              |
| ThinkPad T450                      | [Link](https://github.com/jsassu20/ThinkPad-T450-Mojave)     |                                                              |                                                              |
| ThinkPad T450s                     | [Link](https://github.com/EchoEsprit/Hackintosh-Catalina-OpenCore-Lenovo-T450s-efi) [Link](https://github.com/jianzhao0806/ThinkPad-T450S-Hackintosh)<br />[Link](https://github.com/racka98/Lenovo-Thinkpad-T450-T450s-Hackintosh-Guide-Opencore) [Link](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad T460 series                 | [Link](https://github.com/tluck/Lenovo-T460-Clover)          | [Link](http://www.insanelymac.com/forum/topic/315451-guide-lenovo-t460-macos-with-clover/) | Supports the T460, T560, T470<br /> and T470p, 4 models               |
| ThinkPad T460p                     | [Link](https://github.com/totemofwolf/Thinkpad-T460p-OSX-EFI) |                                                              |                                                              |
| ThinkPad T460s                     | [Link](https://github.com/simprecicchiani/Thinkpad-T460s-macOS-OpenCore) |                                                              |                                                              |
| Thinkpad T470                      | [Link](https://github.com/evlon/t470p-oc) [Link](https://github.com/t0mmas0/T470-7300u-Hackintosh) |                                                              | I7-7500u                                                     |
| Thinkpad T470S                     | [Link](https://github.com/Altairko/Lenovo-T470s-Clover) [Link](https://github.com/YBN-JUAN/T470s-OpenCore-EFI) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) `00JT494` Lenovo version |
| ThinkPad T470p                     | [Link](https://github.com/lohcve/EFI_T470P)                  | [Link](https://github.com/lohcve/EFI_T470P/blob/master/README.md) | ThinkPad T470p                                               |
| ThinkPad T480                      | [Link](https://github.com/rhkjyn/T480-Hackintosh-FULL) [Link](https://github.com/stefanospin7/thinkpad-t480-hackintosh-tahoe) [Link](https://github.com/EETagent/T480-OpenCore-Hackintosh) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T480s                     | [Link](https://github.com/kk1987/T480s-hackintosh) [Link](https://github.com/bdragonh/T480S-BIGSUR-EFI)<br />[Link](https://github.com/bdragonh/T480S-BIGSUR-EFI) [Link](https://github.com/afh21-21/Thinkpad-T480s-Hackintosh-With-Touch) | [Link](https://github.com/kk1987/T480s-hackintosh/blob/master/README.md) | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T480s                     | [Link](https://github.com/kk1987/T480s-hackintosh) <br /> | [Link](https://github.com/kk1987/T480s-hackintosh/blob/master/README.md) | ThinkPad T480s<br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| ThinkPad T490                      | [Link](https://github.com/yusifsalam/t490-macos) [Link](https://github.com/5T33Z0/Thinkpad-T490-Hackintosh-OpenCore) [Link](https://github.com/SanketRohilla/ThinkPad-T490-Hackintosh) |                                                              | Sonoma ~ Tahoe |
| ThinkPad X13 | [Link](https://github.com/lieInYourCloset/Thinkpad-X13-Hackintosh) | | i5-10210U / OpenCore |
| ThinkPad T14 G2 (Intel) | [Link](https://github.com/itzfurizugg/T14G2-Intel-EFI) [Link](https://github.com/BrunoBBS/thinkpad-T14-Gen2-hackintosh) [Link](https://github.com/alvanmarsel-prog/ThinkPad-T14-Gen2-Hackintosh-HDMI-Audio) | | OpenCore / OpCore-Simplify; WhateverXe 0.9.0 HDMI audio + hotplug (Sequoia 15.8.5) |
| ThinkPad T14 Gen 1 | [Link](https://github.com/yuxunyang/ThinkPad-T14-Gen1-Hackintosh) [Link](https://github.com/MultimediaLucario/Lenovo-ThinkPad-T14-Gen-1-Intel) [Link](https://github.com/Baio1977/Lenovo-Thinkpad-T14) | | i7-10510U / UHD 620 / Sequoia 15.8.3 / OC 1.0.8 |
| ThinkPad T14 Gen 4 (Intel 13th) | [Link](https://github.com/chxnathanaels/T14g4-hackintosh) | | i7-1355U / Iris Xe / Tahoe 26.7.1 |
| Lenovo 83DG (i7-14700HX) | [Link](https://github.com/a67676767/lenovo-83dg-sequoia) | | i7-14700HX / RTX 4060 Laptop / Sequoia 15 / OC (ELAN06FA touchpad + 13 USB ports) |
| ThinkPad A485 | [Link](https://github.com/Rembosss/A485-Hackintosh) | | Ryzen 3 PRO 2300U / Vega 6 / RTL8822BE / Tahoe 26.7.3 / OC 1.0.8 (EFI v18c) |
| Lenovo ThinkBook 14+ 2023 AMD | [Link](https://github.com/CarlShen114514/Thinkbook-14p-2023-hackintosh) | | Ryzen 7 7735H / Radeon 680M / AX210 / ALC257 / Tahoe 26.7.2 / OC 1.0.9 (build pinned to 25G332) |
| ThinkPad X380 Yoga | [Link](https://github.com/kotakbiasa/ThinkPad-X380-Yoga-Hackintosh) | | OpenCore |
| ThinkPad E16 Gen 3 | [Link](https://github.com/keenerdavid18/thinkpad-e16-gen3-hackintosh) | | Core 7 240H / Iris Xe (NootedGreen) / Tahoe |
| Changwang CW56-58 | [Link](https://github.com/wyfhbb/CW56-58-5825U-Hackintosh) | | Ryzen 7 5825U / RyzenHV / Sequoia |
| ThinkPad X1 Carbon 6th Gen (OC 1.0.2) | [Link](https://github.com/SanketRohilla/ThinkPad-X1C6-Hackintosh) | | 20KG / post-install kit |
| Thinkpad T495 | [Link](https://github.com/EraserCN/ThinkPad-T495-Hackintosh) | | |
| ThinkPad T530                      | [Link](https://github.com/m1qnet/ThinkPad-T530-Hackintosh) [Link](https://github.com/5T33Z0/Lenovo-T530-Hackinosh-OpenCore) [Link](https://github.com/sum1n-human/Lenovo-T530-Hackintosh-EFI) [Link](https://github.com/5T33Z0/Lenovo-T530-Hackintosh-OpenCore) |                                                              | i5-3380M / HD 4000 OCLP root patch / Sequoia 15.8.3 + Tahoe 26.7.3 / OC 1.0.7 |
| ThinkPad T570                      | [Link](https://github.com/zxr615/ThinkPadT570_EFI)           |                                                              |                                                              |
| ThinkPad T580                      | [Link](https://github.com/CrazyPegAsus/ThinkPad-T580-Hackintosh) [Link](https://github.com/athlonreg/ThinkPad-T580-i7-8550u) |                                                              | Credits: [CrazyPegasus](https://github.com/CrazyPegasus) / i7-8550U version OC 1.0.8 (target Tahoe 26.7.3 not verified on real hardware) |
| Lenovo U330/U430/U530 series         | [Link](https://github.com/RehabMan/Lenovo-U430-Touch-DSDT-Patch) | [Link](https://www.tonymacx86.com/threads/guide-lenovo-ideapad-u330-u430-u530-using-clover-uefi.261722/) |                                                              |
| Lenovo V1000                       | [Link](https://github.com/LiuJiangshan/Lenovo-V1000-FHD)     |                                                              | Lenovo Xiaoxin V1000 FHD                                     |
| Lenovo V110-15ISK                  | [Link](https://github.com/ciccio-90/Lenovo_V110-15ISK_Hackintosh_OpenCore_macOS) |                                                              | i3-6006U                                                     |
| Lenovo V3000                       | [Link](https://github.com/Xc2333/Hackintosh-Lenovo-v3000-ISE) | [Link](https://github.com/Xc2333/Hackintosh-Lenovo-v3000-ISE/blob/master/README.md) | Lenovo V3000                                                 |
| Lenovo V310 15iKB                  | [Link](https://github.com/jacobmesier/V310-Hackintosh) [Link](https://github.com/ShirasuAzusa2233/Lenovo-V310-14IKB-Hackintosh)       |                                                              |                                                              |
| Lenovo V330 15IKB                  | [Link](https://github.com/Leebais/v330-15ikb-clover)         | [Link](https://www.tonymacx86.com/threads/guide-lenovo-v330-15ikb-using-clover-uefi-hotpatch.265841/) |                                                              |
| Lenovo V730-15IKB                  | [Link](https://github.com/VictorScilifen/LenovoV730-15IKB-Hackintosh) |                                                              |                                                              |
| Lenovo ThinkPad W530               | [Link](https://github.com/nghiant96/EFI-Thinkpad-W530-Hackintosh) |                                                              |                                                              |
| Lenovo-WEI6 (Wei 6)                  | [Link](https://github.com/Tamshen/Lenovo-WEI6-Pro-13-IWL-Hackintosh) |                                                              | **Lenovo Thinkbook 13S**                                     |
| Lenovo xiaoxin air13 6th           |                                                              |                                                              | Intel Core i5 6200U                                          |
| Lenovo XiaoXin Air 13 IWL          | [Link](https://github.com/daliansky/Lenovo-Air13-IWL) [Link](https://github.com/darpaxyz/Lenovo-Air13-IWL-Hackintosh) <br /> | [Link](https://blog.daliansky.net/Lenovo-Xiaoxin-Air-13-macOS-Mojave-installation-tutorial.html) | LenovoXiaoxin Air 13 2018 IWL<br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Air 13 2021 (Intel) | [Link](https://github.com/mofapifeng1202/xiaoxin-2021-air-intel-hackintosh) | | 2021 Intel version |
| Lenovo XiaoXin Air15 IKBR          | [Link](https://github.com/czy1024/XiaoXin-Air15-IKBR-2018-EFI) [Link](https://github.com/wtsjw/XiaoXin-Air15-IKBR-2018-EFI) |                                                              |                                                              |
| Lenovo XiaoXin14 IWL 2019          | [Link](https://github.com/superbboy/Lenovo-XIAOXIN-14-2019-IWL-Hackintosh) |                                                              | Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Air 14 2019 IML     | [Link](https://github.com/lietxia/XiaoXinAir14IML_2019_hackintosh) |                                                              | Xiaoxin Air14-2019 IML 10th gen i5-10210U                          |
| Lenovo XiaoXin Pro 13 2019/2020    | [Link](https://github.com/daliansky/XiaoXinPro-13-2019-hackintosh) [Link](https://github.com/zhouxiangfeng/XiaoXinPro13-Hackintosh-Sequoia-OC) [Link](https://github.com/evan-zhou-888/XiaoXinPro13-Hackintosh-Sequoia-OC) [Link](https://github.com/guoymai/xiaoxin-pro13-2019-tahoe-hackintosh) [Link](https://github.com/daliansky/XiaoXinPro-13-hackintosh) |                                                              | LenovoXiaoxin Pro 2019, Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo XiaoXin Chao 5000           | [Link](https://github.com/Xc2333/Hackintosh-Lenovo-chao5000) [Link](https://github.com/masonsxu/Hackintosh-Lenovo-Chao5000) |                                                              | Lenovo Chao 5000                                                  |
| Lenovo XiaoXin Rui 7000            | [Link](https://github.com/Erf172/Lenovo_XiaoXin_Rui7000_Hackintosh) | [Link](https://github.com/Erf172/Lenovo_XiaoXin_Rui7000_Hackintosh/blob/10.12/README.md) |                                                              |
| Lenovo XiaoXin Chao 7000           | [Link](https://github.com/periky/lenovo-xiaoxinchao7000-14ikbr-efi) |                                                              | Lenovo Xiaoxin Chao 7000, 14",<br />12.5", 13.3" already supported; 15" and <br />full 13.3" support will follow.<br />Stay tuned... |
| Lenovo XiaoXin V4000               | [Link](https://github.com/IBeliveDream/i7-5500u-macos)       |                                                              |                                                              |
| Lenovo Xiaoxin-15ARE 2020 | [Link](https://github.com/Zrc00/Lenovo-Xiaoxin-15ARE-AMD-4800U-Hackintosh) | | AMD 4800U |
| ThinkBook 13s G3 | [Link](https://github.com/HornHon/ThinkBook-13s-G3-ACN-OpenCore) | | AMD 5600U |
| ThinkPad X1 3rd                    | [Link](https://github.com/shockingpants/ThinkpadX1Y3) [Link](https://github.com/daipham31/ThinkPadX1-Gen3-EFI-Catalina)<br />[Link](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) | [Link](https://www.tonymacx86.com/threads/guide-thinkpad-x1-yoga-3rd-gen-20ld-with-mojave.261823/) | ThinkPad X1 3rd gen                                             |
| ThinkPad X1 Carbon 2015            | [Link](https://github.com/transtone/hackintosh/tree/master/x1c-2015) [Link](https://github.com/Derekxxzzyy/Thinkpad-X1-Carbon-3rd-Hackintosh-OC-EFI) <br />[Link](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad X1 Carbon 2016            | [Link](https://github.com/lzjqsdd/Thinkpad-X1C4-Hackintosh)  |                                                              | ThinkPad X1 Carbon 4th Gen                                   |
| ThinkPad X1 Carbon 5th gen         | [Link](https://github.com/B0hrer/Thinkpad-x1c-5th-gen-Hackintosh) |                                                              | (5th gen, released 2017)                                     |
| ThinkPad X1 Carbon 6th Gen         | [Link](https://github.com/tylernguyen/x1c6-hackintosh) [Link](https://github.com/RyoIkarashi/hackintosh-x1c6-with-native-wifi-card)<br />[Link](https://github.com/kushwavez/lenovo-x1c6-clover-efi) [Link](https://github.com/rattawat007/ThinkPad-X1C6-Hackintosh-Public) [Link](https://github.com/Jarvisnguyen99/hackintosh-thinkpad-x1-carbon-gen-6) | [Link](https://github.com/tylernguyen/x1c6-hackintosh/blob/master/README.md) | Thinkpad X1 Carbon 6th Gen                                   |
| ThinkPad X1 Yoga / Carbon          | [Link](https://github.com/LukaJankovic/Thinkpad-X1-20FQ-Hackintosh) | [Link](https://github.com/LukaJankovic/Thinkpad-X1-20FQ-Hackintosh/blob/master/README.md) | Thinkpad X1 Yoga / Carbon                                    |
| ThinkPad X1 Yoga 2018              | [Link](https://github.com/Jamesxxx1997/thinkpad-x1-yoga-2018-hackintosh) |                                                              |                                                              |
| ThinkPad X1 Extreme                | [Link](https://github.com/Errrneist/Hackintosh-Thinkpad-X1-Extreme) [Link](https://github.com/zysuper/Thinkpad-X1-extreme-EFI) | [Link](https://www.tonymacx86.com/threads/macos-10-14-0-thinkpad-x1-extreme-igpu-issue.263916/) | This looks like the X1 Extreme,<br />which several people asked about, so that saves us the trouble |
| ThinkPad X1C 6th                   | [Link](https://github.com/tylernguyen/x1c6-hackintosh)       | [Link](https://github.com/tylernguyen/x1c6-hackintosh/blob/master/README.md) | ThinkPad X1c 6th                                             |
| Thinkpad X1 Carbon Gen 7           | [Link](https://github.com/aidanchandra/x1c7-hackintosh)      |                                                              |                                                              |
| Thinkpad X1 Carbon Gen 8           | [Link](https://github.com/gammons/laptop-hackintosh-efi) [Link](https://github.com/liqili/Hackintosh-Thinkpad-EFI-X1C8)     |                                                              | liqili:Ventura 13.7.8 / AX201 / OC 1.0.7 |
| ThinkPad X13                     | [Link](https://github.com/shuai132/ThinkPad-X13-EFI)                                                                                                                                                                                                                                                                                |                                                                                                                                                               | i5-10210u                                                                         |
| ThinkPad X220                      | [Link](https://github.com/b-ggs/x220-hackintosh)             | [Link](https://github.com/b-ggs/x220-hackintosh/blob/master/README.md) | Supports 10.14+                                                  |
| ThinkPad X220                      | [Link](https://github.com/laris/Hackintosh-ThinkPad-X220-MacOS) |                                                              | ThinkPad-X220                                                |
| ThinkPad X230                      | [Link](https://github.com/littlegtplr/Hackintosh-X230-macOS) [Link](https://github.com/mighildotcom/X230-Hackintosh) | [Link](https://github.com/littlegtplr/Hackintosh-X230-macOS/blob/master/README.md) | ThinkPad X230                                                |
| ThinkPad X230                      | [Link](https://github.com/banhbaoxamlan/X230-Hackintosh)     |                                                              | ThinkPad X230                                                |
| ThinkPad X230i                     | [Link](https://github.com/fivestrong/Hackintosh-X230i-macOS) |                                                              |                                                              |
| ThinkPad X250                      | [Link](https://github.com/Janolan/x250-hackintosh) [Link](https://github.com/qwerty12/X250-Hackintosh) [Link](https://github.com/teddytaod/mac-catalina-thinkpad-x250) [Link](https://github.com/CLAY-BIOS/Lenovo-ThinkPad-T450s-Hackintosh-Big-Sur-OpenCore) |                                                              |                                                              |
| ThinkPad X260 series                 | [Link](https://github.com/daliansky/ThinkPad-X260-hackintosh) | [Link](https://github.com/daliansky/ThinkPad-X260-hackintosh/blob/master/README.md) | ThinkPad X260<br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Thinkpad x390-yoga                 | [Link](https://github.com/Liu-wenxiang/Thinkpad-X390-Yoga-Clover) |                                                              |                                                              |
| ThinkPad X390                      | [Link](https://github.com/mendax1234/ThinkpadX390-Opencore-EFI) | [Link](http://bbs.pcbeta.com/viewthread-1852139-1-1.html)    | ThinkPad X390 (39CD)                                          |
| ThinkPad Z16 Gen 1 (21D4FVT001) | [Link](https://github.com/DocPang/ThinkPad-Z16-Gen1-Hackintosh-OpenCore) | | Ryzen 7 PRO 6850H / 6950H / 6650H / Radeon 680M + RX 6500M / 16" 4K OLED / OC 1.0.8 / Tahoe 26.7.3 |
| Lenovo Y50 (70) series                | [Link](https://github.com/RehabMan/Lenovo-Y50-DSDT-Patch) <br />[Link](https://github.com/GeekyCoder7/OpenCore-EFI-Lenovo-Y50-70) | [Link](https://www.tonymacx86.com/threads/guide-lenovo-y50-uhd-or-1080p-using-clover-uefi.261723/) | Y50 (70) 1080P and 4K versions<br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Lenovo IdeaPad 530s                | [Link](https://github.com/corint1/Hackintosh-Lenovo-IdeaPad-530s-14ikb) |                                                              | Thanks: [39 jun xiaobing zhang](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo Ideapad S340/S540           | [Link](https://github.com/IvanAleksandrov94/Lenovo-s340-s540-Big-Sur-OpenCore-i5-8265u) |                                                              |                                                              |
| Lenovo IdeaPad Y410P               | [Link](https://github.com/Z39/Y410p-OS-X-Clover-Hotpatch)    |                                                              | Thanks: [39 jun xiaobing zhang](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo IdeaPad Y430P               | [Link](https://github.com/Z39/Y430p-OS-X-Clover-Hotpatch)    |                                                              | Thanks: [39 jun xiaobing zhang](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo IdeaPad Y510P               | [Link](https://github.com/Z39/Y510p-OS-X-Clover-Hotpatch)    |                                                              | Thanks: [39 jun xiaobing zhang](http://i.pcbeta.com/space-uid-4472739.html) |
| Lenovo Y520/Y720                   | [Link](https://github.com/the-braveknight/Lenovo-Y520-macOS) [Link](https://github.com/adrianjagielak/lenovo_y520_efi) | [Link](https://www.tonymacx86.com/threads/guide-lenovo-legion-y520-y720-using-clover-uefi.261009/) | Lenovo Y520 and Y720                                            |
| Lenovo Legion 5 17ACH6H | [Link](https://github.com/danielrumata/Legion-5800H-Hackintosh) |  | AMD Ryzen 5800H & NVIDIA RTX 3060 |
| Legion 5 15IMH05a                | [Link](https://github.com/abhishek110022/Legion-5-15IMH05a-Hackintosh)                                                                                                                                                                                                                                                              |                                                                                                                                                               |                                                                                   |
| Legion 5 15ARH05H | [Link](https://github.com/Aliezan/Legion-5-15ARH05H-EFI) | | **AMD RYZEN7 4800H** |
| Lenovo Legion 5i                   | [Link](https://github.com/LuckyCrack/Legion-5i-EFI) [Link](https://github.com/abhishek110022/Legion-5-15IMH05a-Hackintosh) |                                                              | i5-10300H                                                    |
| Lenovo Legion Y520                 | [Link](https://github.com/adrianjagielak/lenovo_y520_efi)    |                                                              |                                                              |
| Lenovo Legion Y530                 | [Link](https://github.com/adrianjagielak/lenovo_y530_efi)    |                                                              |                                                              |
| Lenovo Legion Y545                 | [Link](https://github.com/indowebdeveloper/LegionY545_BigSur) |                                                              |                                                              |
| Lenovo Y700-17ISK | [Link](https://github.com/thedaveesky/lenovo-y700-hackintosh) | | |
| Lenovo Legion Y7000                | [Link](https://github.com/hnie-xwz/EFI)                      | [Link](https://github.com/hnie-xwz/EFI/blob/macOs10.14/readme.md) | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Legion Y7000-1060           | [Link](https://github.com/TioaTyan/Lenovo_Legion_Y7000-1060_Hackintosh) | [Link](https://github.com/TioaTyan/Lenovo_Legion_Y7000-1060_Hackintosh/blob/master/README.md) | Lenovo_Legion_Y7000-1060                                     |
| Lenovo Legion Y7000<br />Y530 series | [Link](https://github.com/xiaoMGitHub/Lenovo_Y7000-Y530_Hackintosh/) [Link](https://github.com/ahossny/Legion-Y530-Hackintosh) |                                                              | Brand-new, fully working EFI with the numeric keypad dropped                                   |
| Lenovo Y7000P 81T1                 | [Link](https://github.com/gclm/Hackintosh-LEGION-Y7000P-I7-9750H) |                                                              | I7-9750H                                                     |
| Lenovo Y9000X                      | [Link](https://github.com/programbw/y9000x) [Link](https://github.com/hsd815/Y9000X-4K-hackintosh) [Link](https://github.com/WangRicky/Y9000X-HACKINTOSH) [Link](https://github.com/snxiang/Y9000X-Hackintosh-FHD-OpenCore) |                                                              | Supports CNVi M.2 cards, recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo R9000P | [Link](https://github.com/EricMoin/R9000P2021-AMD5800H-Hackintosh) | | AMD 5800H |
| Lenovo Y9000X 2020                 | [Link](https://github.com/Corazon0513/Y9000X-2020-i9-Hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Legion Y9000X 2022 (Y9000X IAH7) | [Link](https://github.com/tarnishedxx/hackintosh-y9000x22) | | i5-12500H / Iris Xe / RTX 3060 / 3840x2400 / Tahoe 26.7.3 |
| Lenovo Yoga 3 Pro 1370             | [Link](https://github.com/gdllzkusi/hackintosh--lenovo-Yoga-3-Pro-1370) | [Link](https://github.com/gdllzkusi/hackintosh--lenovo-Yoga-3-Pro-1370/blob/master/README.md) | Lenovo yaga3/pro                                               |
| ThinkPad Yoga 12                   | [Link](https://github.com/gartempe/MacOS-Thinkpad-Yoga-12) [Link](https://github.com/kymodoke/MacOS-Thinkpad-Yoga-12) | [Link](https://github.com/gartempe/MacOS-Thinkpad-Yoga-12/blob/master/README.md) [Link](https://github.com/kymodoke/MacOS-Thinkpad-Yoga-12/blob/master/README.md) |                                                              |
| Thinkpad S1 Yoga 12                | [Link](https://github.com/Huarch/Thinkpad-S1-yoga12-Hackintosh) [Link](https://github.com/tidelust/OC-ThinkPad-Yoga-12) | [Link](https://github.com/Huarch/Thinkpad-S1-yoga12-Hackintosh) |                                                              |
| Lenovo Yoga3 14                    |                                                              |                                                              |                                                              |
| Lenovo Yoga3 11                    |                                                              |                                                              |                                                              |
| Lenovo Yoga 13IKB                  | [Link](https://github.com/dragonflylee/Yoga13-Hackintosh)    |                                                              |                                                              |
| Lenovo Yoga 370                    | [Link](https://github.com/ouxuebo/YOGA370-clover) [Link](https://github.com/geoleonsh/clover-EFI-yoga-370) |                                                              |                                                              |
| Lenovo Yoga X390 | [Link](https://github.com/Chitpixel/X390-OC-EFI) | | |
|  |  | | |
| Lenovo Yoga 520 14IKB              | [Link](https://github.com/gasperTheGhost/Yoga-520-Hackintosh) |                                                              |                                                              |
| Lenovo Yoga 710-14isk 80TY         | [Link](https://github.com/yutayouguan/EFI)                   |                                                              | i5-6200U                                                     |
| Lenovo Yoga 710                    | [Link](https://github.com/xiaoxx970/Hackintosh-Mojave-for-Lenovo-Yoga710) [Link](https://github.com/newham/yoga710-7500u-oc-bigsur)<br />[Link](https://github.com/newham/yoga710-7500u-oc-bigsur) |                                                              |                                                              |
| Lenovo Yoga 720                    | [Link](https://github.com/bugprogrammer/hackintosh/tree/Lenovo-yoga-720-13ikb-7200u) |                                                              | Lenovo Yoga 720-13IKB                                        |
| Lenovo Yoga 720                    |                                                              |                                                              | Lenovo Yoga 720-12IKB                                        |
| Lenovo Yoga 730                    | [Link](https://github.com/dragonflylee/Yoga-730-hackintosh)  |                                                              | Lenovo Yoga 730-13IKB                                        |
| Lenovo Yoga C740-14IML             | [Link](https://github.com/ThrRip/OpenCore-EFI-Laptop-Lenovo-YOGA-C740-14IML) [Link](https://github.com/Carlosjavierdlp/C740-14iml-BigSur) |                                                              |                                                              |
| Lenovo Yoga S740                   | [Link](https://github.com/frozenzero123/YOGA-S740)           |                                                              | i7 1065G7                                                    |
| Lenovo Yoga 910 13IKB              | [Link](https://github.com/wjz304/Hackintosh-EFI-Lenovo-Yoga-910-13IKB) |                                                              |                                                              |
| Lenovo Yoga Duet 2020 | [Link](https://github.com/eenie/YogaDuet-Hackintosh-EFI-OC) [Link](https://github.com/Aben8848/yoga-duet-2020-hackintosh) | | i5-10210U / UHD 620 / AX201 / Sequoia 15.8.5 full touchscreen archive |
| Lenovo Z50 (40)/70 series             | [Link](https://github.com/the-braveknight/Lenovo-X50-macOS)  | [Link](https://www.tonymacx86.com/threads/guide-lenovo-z50-70-z40-70-g50-70-g40-70-using-clover-uefi.261787/) | Lenovo Z50-70/Z40-70 Lenovo G50-70/G40-70                    |
| Lenovo Miix510                     | [Link](https://github.com/Aexus/hackintosh-ideapad-miix510) [Link](https://github.com/liuwaei/Lenovo-Miix510-EFI-Clover-for-MacOS-10.14.X) |                                                              | Lenovo-Miix510                                               |
| Lenovo Miix-520                    | [Link](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) | [Link](https://github.com/acai66/lenovo-miix-520-hackintosh-10.14-CLOVER) | Lenovo-Miix-520                                              |
| Lenovo Miix4                       |                                                              |                                                              | Lenovo-Miix4 (700)                                          |
| Lenovo Miix720                     | [Link](https://github.com/jennie26/Lenovo-Miix-720-Hackintosh) |                                                              |                                                              |
| Thinkstation P910                  | [Link](https://github.com/crazyi/Hackintosh_Thinkstation_P910) |                                                              |                                                              |
| Lenovo Yoga 920 13IKB              | [Link](https://github.com/qxuchn/YOGA920-Hackintosh)         |                                                              |                                                              |
| Lenovo Yoga 9 15IMH5 | [Link](https://github.com/sunbos/Yoga-9-15IMH5-Hackintosh) | | I9-10980HK |
| Lenovo Z410                        | [Link](https://github.com/chencaidy/Hackintosh-OC-Lenovo-Z410) |                                                              |                                                              |
| ThinkPad T470 | [Link](https://github.com/ShimotsukiMerin/T470-Hackintosh) |  | OpenCore |
| ThinkPad T470s | [Link](https://github.com/Alexljz789/Thinkpad-T470s-Ventura-EFI) | | Ventura / OC / Sunrise Point |
| Lenovo Legion 5 Pro 2025 | [Link](https://github.com/KSLengYu/Legion5Pro-2025-Hackintosh) |  | Arrow Lake-HX + RTX 5070 + MT7925 / Tahoe 26.7.3 (experimental) |
| Lenovo Legion 5 Pro 2022 | [Link](https://github.com/ToadOnbekend/Lenovo-Legion-5-Pro-2022-6800H-Hackintosh-EFI) | | Ryzen 7 6800H / Radeon 680M / Sequoia 15 |
| Lenovo Yoga Slim 6 14IRH8 | [Link](https://github.com/palermostest25/lenovo-yoga-slim-6-14irh8-hackintosh) |  | i7-13700H / Iris Xe (WhateverXe) / OLED / Tahoe 26.7.2 |
| ThinkPad T14s Gen 6 | [Link](https://github.com/jiachao2020/t14s-hackintosh) | | Snapdragon X1E-78-100 / native macOS 27 arm64e adaptation (based on sqlsec/Snapdragon-Hackintosh) |
| ThinkPad T14 Gen3 | [Link](https://github.com/kiki59665/ThinkPad-T14-Gen3-Hackintosh-EFI) | | i5-1250P / Iris Xe WhateverXe / Tahoe 26.7.3 / OC 1.0.8 / MacBookPro16,2 |
| Lenovo IdeaPad Slim 5 14AKP10 | [Link](https://github.com/farhnkrnapratma/hackintosh-ideapad-slim5-ryzen-ai) | | Ryzen AI 5 330 (Zen 5) / Tahoe 26 install notes and scripts |
| Lenovo Legion R9000P 2025 (ADR10) | [Link](https://github.com/keqiangxiao520/Legion-R9000P-ADR10-Tahoe-OC) | | Ryzen 9 8945HX / RTX 5060 / RTL8922AE / Tahoe Wi-Fi fix notes |
| Lenovo G50-70 (type 20351) | [Link](https://github.com/artsbyankit/g50-70-monterey-hackintosh) | | i3-4030U Haswell / HD 4400 / 12GB DDR3 / CX20751/2 alcid=3 / RTL8723BE (no Wi-Fi) / battery dead, sleep untested / OC 1.0.8 / Monterey 12.7.6 / MacBookPro11,4 |
| ThinkPad T14p Gen 1 2023 (21J70009CD) | [Link](https://github.com/marshaltang/t14p-2023-irisXe-Hackintosh) | | i5-13500H / Iris Xe 0xA7A0 2240×1400 / WhateverXe 0.9.0 + Graphics 0.4.6 / AX211 ForbiddenItlwm 0.7.0 / Conexant SN6140 layout-id=15 / Tahoe 26.7.1 / OC 1.0.8 |
| Lenovo Qitian A7400 AIO | [Link](https://github.com/fushuqian/Hackintosh-for-Lenovo-A7400-AIO-PC) | | Motherboard 15133-1 H110 / i3-6100 / HD 530 / ALC235 / BCM4360 / Monterey 12.7.6 / OC 1.0.8 / iMac17,1 |
| ThinkBook 16 G5+ APO (21J2) | [Link](https://github.com/asdf12303116/Lenove-ThinkBook-G5-APO-Hackintosh) | | R7 7840H / 780M 1002:15BF / Tahoe 26.6.2 / OC 1.0.8 / MacBookPro16,1 / RTL8168 wired only / audio, Wi-Fi/Bluetooth, battery, sleep not enabled |
| Xiaoxin Pro 14 2021 (82GH) | [Link](https://github.com/fujione/xiaoxin-pro14-2021-hackintosh) | | i5-1135G7 / Iris Xe 8086:9A49 / AX201 / SK Hynix BC711 512GB / Tahoe 26.7.4 / OC 1.0.8 / MacBookPro16,2 / SMBIOS must be replaced |
| Lenovo IdeaPad 320 | [Link](https://github.com/Long0823-1/IdeaPad-320-Hackintosh) | | i5-8250U / UHD 620 / ALC230 / ELAN0611 / macOS 26 Tahoe / MacBookPro15,2 |
| Lenovo Yoga Slim 7-13ACN05 (82CY) | [Link](https://github.com/nostalfinals/Lenovo-82CY-Hackintosh) | | macOS Sequoia (in progress, AI-assisted) |
| Lenovo Y7000 2019 (i5-9300F) | [Link](https://github.com/bppec/Lenovo-Y7000-2019-Hackintosh) | | i5-9300F no iGPU / GTX 1650 / AC 9560 / NullMoth 3.3 / Tahoe 26.7.5 (owner's machine archive) |
| Lenovo ThinkBook 16p G6 IAX (2025 Intel) | [Link](https://github.com/okk788/ThinkBook-16p-1401-Hackintosh) | | Core Ultra 7 255HX / RTX 5060 / 1401 3.4.1 / Tahoe 26.7.5 / OC 1.0.9 derived |
| Lenovo Xiaoxin 14 IAH8 (83BF) | [Link](https://github.com/3324572/Lenovo-Xiaoxin14-IAH8-Hackintosh) | | i5-12450H / UHD 46A3 / WhateverXe linear plane guard patch / OC 1.0.8 |

### LG

| Model               | Repository                                                     | Guide | Notes     |
| ---------------------- | ------------------------------------------------------------ | -------- | -------- |
| 14Z980-GA50K | [Link](https://github.com/sesnowra/14Z980-GA50K_Hackintosh_EFI) |  | I5-8250U |
| LG Gram 13z980         | [Link](https://github.com/suzuke/LG-Gram-13z980-Opencore)    |          | OC       |
| LG 14U53               | [Link](https://github.com/vivzero/LG14u53-hackintosh)        |          |          |
| LG Gram 14Z90N         | [Link](https://github.com/vivzero/LG-14Z90N-hackintosh)      |          |          |
| LG Gram 14Z970 | [Link](https://github.com/eungyeol15/LG_Gram_14Z970_Hackintosh) | | OpenCore |
| LG Gram 14z980         | [Link](https://github.com/ShiningXu/LG-Gram-macOS)           |          |          |
| LG Gram14 Z990         | [Link](https://github.com/myd986/LG-gram-14z990)             |          |          |
| LG Gram 15Z980-G.AA52C | [Link](https://github.com/ice-black-tea/LG-15Z980)           |          |          |
| LG Gram17 Z90n         | [Link](https://github.com/whca/lg-gram-17z90n-EFI) [Link](https://github.com/AskDavis/LG-Gram-17Z90N) |          | OC 0.6.9 |
| LG Gram Z980           | [Link](https://github.com/ShiningXu/LG-Gram-macOS)           |          |          |
| LG gram Style 16 (16Z90RS) | [Link](https://github.com/coolchenK/LG-gram-16Z90RS-Hackintosh) |          | i5-1340P / Iris Xe / OC 1.0.8 / Sequoia 15.8.2 |
| MSI B650M | [Link](https://github.com/Sanqing678/MSI-B650M-GAMING-PLUS-WIFI-Hackintosh) |  | OpenCore | Ryzen 7 7800X |

### Mechrevo

| Model                 | Repository                                                                                               | Guide                                                           | Notes                                |
| ------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ | ----------------------------------- |
| Mechrevo Z2              | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo Z2 Air          | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X8ti            | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X8ti Plus       | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo S1              | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh) [Link](https://github.com/lgs3137/MR_S1-macOS) [Link](https://github.com/xiaoliutalk/Mechrevo_S1_Hackintosh) | [Link](https://github.com/lgs3137/MR_S1-macOS/tree/master/Install) | I5-8250U/I7-8550u Mx150             |
| Mechrevo S1              | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I5-8265U/I7-8565u Mx250             |
| Mechrevo X2              | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo S1 PLUS         | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X7TI            | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I7-6700HQ/I7 7700HQ                 |
| Mechrevo X7TI-S          | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | I7-7700HQ GTX1070/GTX1060           |
| Mechrevo X6TI            | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-8750H/i5-8300H GTX1050ti/GTX1060 |
| Mechrevo X6TIS           | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    |                                     |
| Mechrevo X1              | [Link](https://github.com/cmbs2019/Mechrevo-Hackintosh)                                                |                                                                    | i7-7700HQ/GTX1060                   |
| Mechrevo Z2 / X8Ti series  | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [Link](https://www.bilibili.com/video/av81263778)                  | Barebone: Tongfang GK5CN6Z/GK5CN5Z    |
| Mechrevo Z2 Air          | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [Link](https://www.bilibili.com/video/av81263778)                  | Barebone: Tongfang GK5CN6X/GK5CN5X    |
| Mechrevo Z2-G / Z2 Air-G | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [Link](https://www.bilibili.com/video/av81263778)                  | Barebone: Tongfang GK5CP6X/GK5CP5X    |
| Mechrevo X3              | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                              | [Link](https://www.bilibili.com/video/av81263778)                  | Barebone: Tongfang GK7CP6R            |
| Mechrevo Umi Pro 2       | [Link](https://github.com/Xhichn/Hackbook_MECHREVO_Umi_Pro_II)                                         |                                                                    |                                     |
| Mechrevo Code01 Ver 2.0 | [Link](https://github.com/gxvince/Hackintosh-Code01) | | Ryzen 7 6800H / Radeon 680M 120Hz Metal 3 / Tahoe 26.7.2 |
| Mechrevo Yilong 15 Pro (8845H) | [Link](https://github.com/NekoMirra/phoenix-hackintosh-toolkit) [Link](https://github.com/marco0158/mechrevo-yilong15pro-hackintosh) | | Ryzen 7 8845H + RTX 4060/4070 Laptop / 780M no driver (NullMoth for H.264-HEVC decode) / MT7922 / Tahoe 26.7.2-26.7.5 |
| Mechrevo Aurora X16 | [Link](https://github.com/LouisMaoKun/MECHREVO-JiguangX16-Hackintosh) | | i7-12800HX + RTX 4070 (no Metal, UHD 770 unsupported on the HX platform) / Intel Wi-Fi / Sequoia 15 / MacBookPro16,2 |
| Mechrevo Kuangshi X | [Link](https://github.com/encoXJH/hackintosh-Mechanical-Revolution) | | i7-14650HX / RTX 5060 (requires 1401 driver) / AX201 / Tahoe 26.7.1 |
| Mechrevo Yaoshi 16Ultra | [Link](https://github.com/hantong1/Mechrevo-255HX-RTX5060-Hackintosh-EFI) | | Core Ultra 7 255HX / RTX 5060 (requires 1401 driver) / Tahoe 26.7.3 / OC 1.0.9 / MacBookPro16,2 |
| Mechrevo Jiaolong 15 Pro | [Link](https://github.com/QAQxiaoyu14/mechrevo-jiaolong15pro-hackintosh-journey) | | Ryzen 7 7435H / RTX 4060 / MT7922 / Sequoia 15.8.4 real-machine journey notes (boot stability experiments) |
| MECHREVO Jiaolong 16 Pro | [Link](https://github.com/Dream-Jiaozi/Jiaolong16Pro-Hackintosh) | | Ryzen 7 H255 + RTX 5050 / Sequoia 15.8.1 / OC config & hardware notes (sanitized) |
| Mechrevo Wujie 15X (8745HS) | [Link](https://github.com/Fffdmin/MECHREVO-WUJIE15X-8745HS-Hackintosh) | | 8745HS / Radeon 780M |
| Mechrevo Hengyue E14 | [Link](https://github.com/GeekZed/Mechrevo-E14-i7-13620H-Hackintosh) | | i7-13620H / Tahoe 26 |7922 / ALC256 / Sequoia 15.8.1 / MacPro7,1 (config reference pack, not a complete EFI) |
| Mechrevo Xingyao14 255 | [Link](https://github.com/yuyufeimike-commits/MECHREVO-Xingyao14-255-780M-macOS-Tahoe-Hackintosh) | | Ryzen 7 H 255 / Radeon 780M / PhxNativeMetal v79 / 120Hz / Tahoe 26.7.3 / OC 1.0.8 |

### MSI

| Model                  | Repository                                                                                                                                                                                                  | Guide                                                                             | Notes            |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | --------------- |
| MAG B460M | [Link](https://github.com/Sanqing678/MSI-MAG-B460M-MORTAR-Hackintosh) [Link](https://github.com/leggod/B460M-MORTAR-Hackintosh) |  | OpenCore | i5-10400F | AMD Radeon RX 5500 |
| MSI GE60 2OC/2OD/2OE      | [Link](https://github.com/xusos/Hackintosh-EFI)                                                                                                                                                           |                                                                                      |                 |
| MSI GE60 2PL-403XCN       | [Link](https://github.com/ice-black-tea/MSI-GE60) [Link](https://github.com/cs950809/MSI-GE60-2PL-403XCN-Hackintosh)                                                                                      |                                                                                      |                 |
| MSI GE63 Raider RGB 8RE   | [Link](https://github.com/skyline75489/Hackintosh-MSI-GE63-Raider-RGB-8RE)                                                                                                                                |                                                                                      |                 |
| MSI GE70 2OE              | [Link](https://github.com/psety/MSI-GE70-2OE-Catalina-Hackintosh)                                                                                                                                         |                                                                                      |                 |
| MSI GE70 2PC              | [Link](https://github.com/alxzoomer/msi-ge70-2pc-hackintosh)                                                                                                                                              |                                                                                      |                 |
| MSI GE72 2QE              | [Link](https://github.com/ksmrp/msi-ge70-2qe-hackintosh)                                                                                                                                                  |                                                                                      |                 |
| MSI GE72VR Apache Pro-416 |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI GF63                  | [Link](https://github.com/oscarrock/hackintosh-msi-gf63-thin-9SC)                                                                                                                                         |                                                                                      |                 |
| MSI GF63 8RD | [Link](https://github.com/yasinerarslan/GF63.8RD.Hackintosh.OpenCore) | | |
| MSI GF63 9SCSR 846VN | [Link](https://github.com/estherowo/MSI-GF63-9SCSR-846VN-OpenCore) | | |
| MSI GF63-10               | [Link](https://github.com/rohanbojja/MSI-GF-63-10) [Link](https://github.com/RicardoSync/hackintosh-msi-gf63-opencore)                                                                                                                                                        |                                                                                      |                 |
| MSI GF63 thin 9sc         | [Link](https://github.com/LongBody/EFi-Hackintosh-MSi-GF63-thin-9sc)                                                                                                                                      |                                                                                      |                 |
| MSI GF63 Thin 9RCX        | [Link](https://github.com/Tetovsk1/MSI-GF63-9RCX-Tahoe-EFI) | | i5-1035G7 / UHD 630 / Wi-Fi / BT / AirDrop / Handoff / macOS Tahoe 26.7.3 / OC 1.0.8 |
| MSI GF63 Thin 9SCXR | [Link](https://github.com/rahulhingve/Hackintosh-MSI-GF63-Thin-9SCXR-Tahoe-NullMoth) [Link](https://github.com/rahulhingve/Hackintosh-Msi-GF63-Thin-9SCXR-Sonoma) | | i7-9750H / UHD 630 + GTX 1650 Max-Q (NullMoth 3.4.1 / Metal 4)/ SimpleHDA 1.0.3 / Tahoe 26.7.4 / MacBookPro16,1 |
| MSI GF75                  | [Link](https://github.com/PeenkLion/Laptop-Hackintosh-EFI)                                                                                                                                            |                                                                                                                                            |                 |
| MSI GL62M 7RD             | [Link](https://github.com/0ranko0P/GL62M-7RD-Hackintosh)                                                                                                                                                  |                                                                                      |                 |
| MSI GL62M 7RDX            | [Link](https://github.com/ForceGT/Hackintosh--MSIGL62M-7RDX) [Link](https://github.com/zqwad/MSI-GL62M-7RDX-OpenCore-EFI)                                                                                                                                              |                                                                                      | i5-7300HQ / HD 630 / Ventura |
| MSI GL62M 7REX            | [Link](https://github.com/rlindsberg/Hackintosh-On-MSI-GL62m-7REX)                                                                                                                                        |                                                                                      |                 |
| MSI GL 63-8RC             | [Link](https://github.com/devendramilmile121/msigl638rc-hackintosh-efi)                                                                                                                                   |                                                                                      |                 |
| MSI GL63-8RE              |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI GL65 Leopard 9SCXR | [Link](https://github.com/dushan12k/msi-gl65-leopard-9scxr-) | | |
| MSI GL72M-7RDX            | [Link](https://github.com/jbwharris/hackintosh-msi-GL72M-7RDX)                                                                                                                                            | [Link](https://github.com/jbwharris/hackintosh-msi-GL72M-7RDX/blob/master/README.md) |                 |
| MSI GP62 6QG-1071XCN      | [Link](https://github.com/chuxubank/MSI-GP62-Hackintosh)                                                                                                                                                  |                                                                                      | MSI GP62       |
| MSI GP76 10th      | [Link](https://github.com/y010204025/MSI_GP76_10th_macOS)  |                                                                                      | MSI GP76 10th; may also work on 9th/10th-gen GT76, GE76, GE66 and GS66, untested, try modifying from here       |
| MSI GS63VR-7RF            | [Link](https://github.com/guitaoliu/MSI-GS63VR-Hackintosh)                                                                                                                                                |                                                                                      |                 |
| MSI GS65	|[Link](https://github.com/charlesSheep/-gs65-opencore-eif#msi-gs65-261n-opencore-eif)	|[GS75](https://github.com/ErrorErrorError/msi-gs65-gs75-hackintosh) [GS75](https://github.com/ErrorErrorError/msi-gs65-8se-opencore-macos)	|		|
| MSI GS65 Stealth Thin 8RF | [Link](https://github.com/vladichimescu/msi-gs65-hackintosh)                                                                                                                                              |                                                                                      |                 |
| MSI GS65 8SE              | [Link](https://github.com/ErrorErrorError/msi-gs65-8SE-hackintosh)                                                                                                                                        |                                                                                      |                 |
| MSI GS65 9SE | [Link](https://github.com/gkShine/MSI_GS65_9SE_EFI) | | |
| MSI GS66 Stealth | [Link](https://github.com/zhujinle/MSI-GS66-Stealth-OC-Hackintosh) | | |
| MSI GS73VR 7RF            | [Link](https://github.com/dogukanoksuz/msi-gs73vr-7rf-macOS)                                                                                                                                              |                                                                                      |                 |
| MSI GT60 16F4 | [Link](https://github.com/lakent/MSI-16F4-Hackintosh) | | |
| MSI GV62 7RE              | [Link](https://github.com/amogh-w/Hackintosh-MSI-GV62-7RE)                                                                                                                                                |                                                                                      |                 |
| MSI H510M | [Link](https://github.com/oasteroasteroaster-jpg/EFI-MSI-H510M-A-PRO-i5-10400F-RX580) |  | OpenCore | i5-10400F |
| MSI Modern 14 C13M (MS-14J1) | [Link](https://github.com/AadiVIP/msi-modern-14-c13m-tahoe) | | i5-1335U / Iris Xe 80EU / Tahoe 26.7.1 / OC 1.0.8 (onboard audio not working) |
| MSI Modern 14 C12MO | [Link](https://github.com/developerasaad/AlderLakeAudio) | | i5-12450H / ALC256 / Sequoia (custom AppleALC + TGLDmic microphone driver) |
| MSI Modern 15 A10M        | [Link](https://github.com/hla63/Msi-modern-15-Hackintosh) [Link](https://github.com/AndresGarciaSobrado91/MSI-Modern15-Hackintosh)                                                                        |                                                                                      |                 |
| MSI Modern 15 A5M         | [Link](https://github.com/saeidex/ryzentosh-msi-modern-15)                                                                                                                                                |                                                                                      | AMD Ryzen 5 5500u |
| MSI PL62 7RC              | [Link](https://github.com/juanlatorre/MSI-PL62-7RC-OC-Hackintosh)                                                                                                                                         |                                                                                      | Intel i5-7300HQ |
| MSI Prestige 15           | [Link](https://github.com/KerKerOgh/MSI-Prestige-15-Hackintosh) [Link](https://github.com/wgjas2/MSI-Prestige-15-Hackintosh)<br />[Link](https://github.com/naturalBlacksmith/hackintosh-msi-prestige-15) |                                                                                      |                 |
| MSI PS63 Modern 8RC       |                                                                                                                                                                                                           |                                                                                      |                 |
| MSI-GV62_7RD | [Link](https://github.com/rahulsinghaspqwv/MSI-GV62_7RD-EFI-Hackintosh) |  | i7-7700HQ | Intel UHD Graphics |
| MSI-GS66 | [Link](https://github.com/SummerEmber/MSI-GS66) |  | OpenCore | i7-10750H | Intel UHD Graphics |
| MSI Z790 Gaming | [Link](https://github.com/Lortunate/msi-z790-i7-14700kf-hackintosh) |  | OpenCore | i7-14700kf | AMD Radeon RX 6750 |
| MSI B850M-G | [Link](https://github.com/icliberen/hackintosh-opencore-sequoia-tahoe-msi_b850m_g-ryzen5_9600x-rx570-rx5500xt) |  | OpenCore | ryzen5 | AMD Radeon rx5500 |


### Razer Blade

| Model                           | Repository                                                     | Guide                                                     | Notes                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Razer Blade 15 Base Model          | [Link](https://github.com/DocSystem/razerbladehackintosh) [Link](https://github.com/Mother-FKR/RazerBlade15-Base-Model-Hackintosh_macOS_Big_Sur) | [Link](https://github.com/Mother-FKR/RazerBlade15-Base-Model-Hackintosh_macOS_Big_Sur) | Link 2 supports `Big Sur`                                         |
| Razer Blade Stealth | [Link](https://github.com/widmonstertony/razer-blade-stealth-hackintosh) [Link](https://github.com/widmonstertony/Razer-Blade-Stealth-2018-Hackintosh) | | i7-8550U / UHD 620 / 2018 Mojave config (full features after swapping to BCM94352Z) |
| Razer Blade 15 Advanced            | [Link](https://github.com/doanhmaple/Razer-Blade-15-Advanced-2018-Hackintosh) [Link](https://github.com/Errrneist/Hackintosh-Razer-Blade-Advanced) |                                                              | i7-8750H Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| Razer_Blade_Advanced_early_2019    | [Link](https://github.com/stonevil/Razer_Blade_Advanced_early_2019_Hackintosh) |                                                              | [Link](https://github.com/stonevil/Razer_Blade_Advanced_early_2019_Hackintosh) |
| Razer Blade 17 Pro 2020            | [Link](https://github.com/steelbrain/razer-blade-17-pro-2020-hackintosh) |                                                              |                                                              |
| Razer Blade 16 (2023) | [Link](https://github.com/widmonstertony/Razer-Blade-16-Hackintosh) | | i9-13950HX + RTX 4090 Laptop / macOS Tahoe 26.7.1 / re-extracted and verified 2026-12-02 |
| Razer Blade 15 Advanced 2021 (RTX 3070) | [Link](https://github.com/kaminzhi/razer-blade-15-advanced-2021-hackintosh) | | i7-11800H / UHD 8086:9A60 + RTX 3070 10DE:249D / Sequoia 15.8.5 / OC 1.0.9 DEBUG / MacBookPro16,2 / EFI/OC-iGPU iGPU + EFI/OC dGPU / model-specific only |

### Samsung

| Model                        | Repository                                                     | Guide | Notes |
| ------------------------------- | ------------------------------------------------------------ | -------- | ---- |
| Surface-Pro-5-i7-Variant-OC | [Link](https://github.com/bruhmeme1234/Surface-Pro-5-i7-Variant-OC-Hackintosh) |  | OpenCore | i7-7660U | Intel Iris Plus |
| M1707 | [Link](https://github.com/Sanqing678/TIMI-TM1707-Hackintosh) |  | OpenCore | i5-8250U | Intel UHD Graphics |
| Samsung Book 11th (i3-1115G4) | [Link](https://github.com/cost-12/Hackintosh-Samsung-Book-INTEL-CORE-I3-1115G4-11TH) | | OpenCore EFI |
| Motorola MotoBook 60 Pro | [Link](https://github.com/sortedcord/MotoBook60Pro-Hackintosh-EFI) | | Core Ultra 5 225H (Arrow Lake-H) |
| Motorola MotoBook 60 (GT215) | [Link](https://github.com/Oppraty/MotoBook-60-Pro-GT215-Hackintosh) | | Core 5 220H (Arrow Lake-H) |
| Dell Latitude 7430 | [Link](https://github.com/iqsanfm/Dell-Latitude-7430-Hackintosh) [Link](https://github.com/FarelRA/7430-hackintosh) | | i7-1265U / Iris Xe / Tahoe 26.7.1 |
| Dell Latitude 7280 | [Link](https://github.com/amane1234/Latitude-7280-EFI-opencore) | | i5-8250U / UHD 630 / OpenCore |
| Acer Aspire 7 A715-59G | [Link](https://github.com/ZarXD/Acer-Aspire-7-A715-59G-Hackintosh-EFI) | | i5-13420H / Iris Xe + RTX 4050 |
| Lenovo ThinkBook 16p 2025 G6 ADR | [Link](https://github.com/Yangcheng811/ThinkBook-16p-2025-G6-ADR-Hackintosh) | | Ryzen 9 8945HX + RTX 5060 + MT7925 |
| MSI GF63 Thin 10SCSR | [Link](https://github.com/p3perLTU/MSI-GF63-Thin-10SCSR-Hackintosh) | | i5-1035G7 / LSPCON HDMI / Tahoe | [Link](https://github.com/pablo-biasco-411953/gf63-thin-10sc-tahoe-efi) GTX 1650 Max-Q / NullMoth Metal 4 |
| Acer Nitro Lite 16 NL16-71G | [Link](https://github.com/mrgoba5/Acer-Nitro-Lite-16-Hackintosh-Tahoe) | | i7-13620H + RTX 3050 / Tahoe 26 |
| One-Netbook OneNetbook 4 / OneMix 4 | [Link](https://github.com/shengchichill/OneNetbook4-Hackintosh) | | i5-1130G7 / Iris Xe 9A40 |
| ASUS TUF Gaming A15 FA507UU | [Link](https://github.com/Winston-zzx/ASUS-FA507UU-Tahoe-EFI) | | Ryzen 7 8845H + RTX 4050 / Tahoe |
| ASUS FX608JMR | [Link](https://github.com/z1537076810-akks/efi-publish) [Link](https://github.com/czx666d/ASUS-FX608JMR-Hackintosh-Multiboot) | | Hackintosh OpenCore EFI,RTX 5060 Metal / RTL8852CE / Sequoia |
| MECHREVO Wujie14 2023 (R7-7735H / 680M) | [Link](https://github.com/zhengyun21/MECHREVO-WUJIE-14-2023-R7-7735H-Hackintosh-OpenCore) | | Radeon 680M / AX210 / Sequoia |
| MECHREVO Wujie14 Lunar Lake | [Link](https://github.com/EndStarry/Mechrevo-Wujie14-LunarLake-Hackintosh) | | Core Ultra 7 256V / Arc 140V / Tahoe 26.7.3 / AWDL 08 / OC |
| Lenovo Rescuer R720 / Y520 | [Link](https://github.com/happylzyy/Hackintosh-Lenovo-R720) | | OpenCore EFI |
| HUAWEI MateBook 13 (2020) | [Link](https://github.com/yal3ay/MateBook13-2020-Hackintosh) | | i5-10210U / UHD 620 / Sequoia |
| Samsung NP300E4C           |                                                              |          |      |
| Samsung NP300E5L           | [Link](https://github.com/bearkfear/SAMSUNG-NP300E5L-HACKINTOSH) |          |      |
| Samsung NP300E5M           |                                                              |          |      |
| Samsung NP350U-2B          | [Link](https://github.com/rahmanhadi/EFI-Clover_SAMSUNG-NP350U) |          |      |
| Samsung NP350XAA-KF3BR     | [Link](https://github.com/augustoperes1/Hackintosh-Essentials-E30-Open-Core) |          |      |
| Samsung NP900X3L (NT900X3L) | [Link](https://github.com/justiceserv/NT900X3L-Hackintosh)   |          |      |
| Samsung NT350XCR-AD5AS          | [Link](https://github.com/PKRN0/Samsung-NT350XCR-AD5AS-Opencore) |          |      |
| Samsung NP950XCR-G58A      | [Link](https://github.com/wei756/NT950XCR-G58A-Hackintosh/blob/master/README-en.md) |          |      |
| Samsung NC10 Plus | [Link](https://github.com/Caipe97/NC10-Plus-Hackintosh) | | Atom N450 / GMA 3150 (GMA 950 kext patch, QE+CI 44.44fps) / OS X 10.6 |
| Samsung Galaxy Book Flex 930QCG | [Link](https://github.com/soul-cat/InterBlackMac) | | i5-1035G4 / Iris Plus / Intel CNVi Wi-Fi + Intel Bluetooth / VoodooI2C / ForbiddenItlwm / Tahoe / MacBookPro16,2 |
| Samsung Galaxy Book NT750XDA-KF59U | [Link](https://github.com/lshbluesky/Samsung-NT750XDA-KF59U-Hackintosh) | | i5-1135G7 Tiger Lake / Iris Xe G7 / ALC256 / AX201 / Samsung I2C touchpad / Catalina 10.15.7 – Sonoma 14 / OC 1.0.8 |

### Shinelon

| Model                       | Repository                                                                                         | Guide                                                                                | Notes                                                                                                            |
| ------------------------------ | ------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Shinelon A40L-i7                   | [Link](https://github.com/i0Ek3/Hackintosh_4_Hasee_Shinelon_A40L)                                | [Link](https://github.com/i0Ek3/Hackintosh_4_Hasee_Shinelon_A40L/blob/master/README.md) |                                                                                                                 |
| Shinelon Yao 7000                   | [Link](https://github.com/jinmu333/Shinelon_YAO_7000_efi)                                        | [Link](https://github.com/jinmu333/Shinalon_YAO_7000_efi/blob/efi/README.md)            | Barebone: Tongfang GK5CN5X, by @jinmu333                                                                          |
| Shinelon Yao 7000                   | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                        | [Link](https://www.bilibili.com/video/av81263778)                                       | Barebone: Tongfang GK5CN5X, by @kirainmoe                                                                         |
| Shinelon Yao 9000-II                | [Link](https://github.com/kirainmoe/hasee-tongfang-macos)                                        | [Link](https://www.bilibili.com/video/av81263778)                                       | Barebone: Tongfang GK5CN6X                                                                                        |
| Hasee X5<br />Shinelon Alpha L9 | [Link](https://github.com/Raysamatoken/macOS-HaseeX5-ShinelonL9)                                 |                                                                                         |                                                                                                                 |
| Shinelon Poison Dart X6                    | [Link](https://github.com/JS1993/Shinelon-X6-EFI)                                                |                                                                                         |                                                                                                                 |
| Shinelon T3TI                      | [Link](https://github.com/283330601/shinelon-t3ti-Hackintosh)                                    |                                                                                         | 9750H+1660TI                                                                                                    |
| Shinelon T50TI                 | [Link](https://github.com/LINGJP/Hackintosh-Shinelon-T50TI-EFI)                                  |                                                                                         |                                                                                                                 |
| Shinelon DC/DD                     | [Link](https://github.com/JoyZgq/EFI-For-CLEVO_W650dd)                                           |                                                                                         | Clevo W650dc, Clevo W650dd                                                                                        |
| Shinelon DC2/DD2                   | [Link](https://github.com/bavelee/DC2_Hackintosh) [Link](https://github.com/yuedashen88/DC2_EFI) | [Link](https://bavelee.cn/index.php/archives/60/)                                       | Barebone: Clevo NB50/60 TJ1/TK1 <br> yuedashen88's modification of BaveLee's earlier EFI, with HDMI hot-plug fixed |
| Shinelon KP3 Plus                  | [Link](http://bbs.pcbeta.com/forum.php?mod=viewthread&tid=1843619&highlight=%C9%F1%D6%DB)        |                                                                                         | Barebone: Clevo N960TC                                                                                         |

### Toshiba

| Model                      | Repository                                                     | Guide | Notes |
| ----------------------------- | ------------------------------------------------------------ | -------- | ---- |
| Toshiba B654L                 | [Link](https://github.com/yxb2018/toshiba-B654L-clover-efi)  |          |      |
| Toshiba L55W C5320            | [Link](https://github.com/martinmenchon/Hackintosh-Toshiba-L55W-C5320) |          |      |
| Toshiba Satellite C805        | [Link](https://github.com/nan1jueze/TOSHIBA-C805-HM76-CLOVER-Hackintosh) |          |      |
| Toshiba L840                  | [Link](https://github.com/dickymuliafiqri/EFI-Toshiba-L840-OC) |          |      |
| Toshiba Satelite Pro L850-1UJ | [Link](https://github.com/soup-bowl/Toshiba-L850-macOS-EFI)  |          |      |
| Dynabook X40-J | [Link](https://github.com/shanthaprasanth/Dynabook-Hackintosh) [Link](https://github.com/shanthaprasanth/Toshiba-Dynabook-Portege-X40-J-Hackintosh) [Link](https://github.com/IMTEKMO/Dynabook-X40-J-Hackintosh-EFI) | | i7-1185G7 / Iris Xe / Tahoe |
| dynabook G83/FP | [luandapipi91](https://github.com/luandapipi91/dynabook-g83fp-10gen-hackintosh-efi) | | i7-10510U / 10th-gen Comet Lake-U |


### XiaoMi

| Model             | Repository                                                                                                                                | Guide                                                                                                    | Notes                                                                                                        |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Mi Notebook 14 2020  | [Link](https://github.com/itsdrnoob/Mi-NoteBook-14-Hackintosh) [Link](https://github.com/jonymonejony/Mi-Notebook-14-Hackintosh-Sequoia-15) |                                                                                                              | Intel Core i5-10210U / i3-10110U / Sequoia 15 / OC 1.0.8 DEBUG (unmaintained, recommend the itsabhishekolkha version) |
| XiaoMi Air 2019      | [Link](https://github.com/szpinc/Hacintosh_MiBookAir13.3_i5-8250U_with_10.13.5)                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air           | [Link](https://github.com/billhhh/MiAir-Hackintosh)                                                                                     | [Link](https://github.com/billhhh/MiAir-Hackintosh/blob/master/README.md)                                   | XiaoMiAir_i7 7500u                                                                                          |
| XiaoMi Air           | [Link](https://github.com/johnnync13/Xiaomi-Mi-Air)                                                                                     | [Link](https://github.com/johnnync13/Xiaomi-Mi-Air/blob/master/README.md)                                   | Xiaomi Air                                                                                                    |
| XiaoMi Air           | [Link](https://github.com/ourfor/Mibook-air)                                                                                            | [Link](https://github.com/ourfor/Mibook-air/blob/master/README.md)                                          | Xiaomi Air                                                                                                    |
| XiaoMi Air           | [Link](https://github.com/whtiehack/XiaoMi-Air)                                                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air           | [Link](https://github.com/johnnync13/Xiaomi-Notebook-Air-6200u)                                                                         | [Link](https://github.com/johnnync13/Xiaomi-Notebook-Air-6200u/blob/master/README.md)                       | Xiaomi Notebook Air                                                                                           |
| XiaoMi Air           | [Link](https://github.com/whtiehack/XiaoMi-Air)                                                                                         | [Link](https://github.com/whtiehack/XiaoMi-Air/blob/master/README.md)                                       | XiaoMi NoteBook Air                                                                                         |
| XiaoMi Air 1gen      | [Link](https://github.com/johnnync13/Xiaomi-Notebook-Air-1Gen)                                                                          |                                                                                                             |                                                               |
| XiaoMi Air Skylake   | [Link](https://github.com/johnnync13/EFI_XIAOMI_NOTEBOOK_AIR_SKYLAKE)                                                                   | [Link](https://github.com/johnnync13/EFI_XIAOMI_NOTEBOOK_AIR_SKYLAKE/blob/master/README.md)                 |                                                                                                             |
| XiaoMi Air Kabylake  | [Link](https://github.com/jasper-wan/Xiaomi-Air-i5-7200U)                                                                               |                                                                                                             | Xiaomi Notebook Air 13.3 i5-7200U fingerprint edition                                                                    |
| XiaoMi Gaming        | [Link](https://github.com/johnnync13/XiaomiGaming)                                                                                      |                                                                                                             |                                                                                               |
| XiaoMi Pro series      | [Link](https://github.com/daliansky/XiaoMi-Pro/releases)                                                                                | [Link](https://blog.daliansky.net/MacOS-installation-tutorial-XiaoMi-Pro-installation-process-records.html) | Xiaomi Pro series                                                                                               |
| XiaoMi Ruby 15.6    | [Link](https://github.com/Jxh98/XiaoMi-Ruby-15.6-2019) [Link](https://github.com/XenOriginal/XiaoMi-Ruby-15.6-UMA-only) |                                                              | ALC256 speakers not working yet<br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) |
| XiaoMi gaming laptop 8th gen  | [Link](https://github.com/daliansky/XiaoMi-GLP)              |                                                              |                                              |
| XiaoMi Air          | [Link](https://github.com/hevervie/Hackintosh_XIAOMI_AIR-13.3) |                                                              |                 |
| XiaoMi Air           | [Link](https://github.com/wilsonnkwan/Hackintosh-Xiaomi-Air-13.3-2018-Catalina)                                                         |                                                                                                             |                                                                                                             |
| XiaoMi Air 13.3      | [Link](https://github.com/teojs/Xiaomi-Air-i7-8550u-EFI)                                                                                |                                                                                                             | i7-8550U                                                                                                    |
| Redmi redmibook mx250 | [Link](https://github.com/ming1234jpi/hackintosh_redmibook)                                                                             |                                                                                                             | i5-8265u,i7-8650u                                                                                          |
| Redmi G               | [Link](https://github.com/Xhichn/Hackbook_Redmi_G)                                                                                      |                                                                                                             |                                                                                                             |
| RedmiBook 14 enhanced edition   | [Link](https://github.com/haoey/-)                                                                                                      |                                                                                                             |                                                                                                             |
| RedmiBook 14 (i7-12700H) | [Link](https://github.com/lipangza/Hackintosh-RedmiBook14-12700H) | | macOS 26.7.3 Tahoe |
| RedmiBook Pro 14 2024 | [Link](https://github.com/TingFeng121/redmibook-pro14-2024-hackintosh-efi) | | Core Ultra 5 125H / boot + Wi-Fi + BT working |
| RedmiBook14II | [Link](https://github.com/codeMauguin/RedmiBook14II-i5-1035G1-EFI) | | i5-1035G1 |
| Xiaomi Redmibook 16  | [Link](https://github.com/elishevatavori/Xiaomi-Redmibook-16-Hackintosh)                                                                |                                                                                                             | i7-1065G7                                                                                                   |
| Redmibook 14 XMA1901-AI | [Link](https://github.com/THLIVSQAZ/Redmibook14-XMA1901-AI-OpenCore) |            | i5-8250u|
| XiaomiRedmiBook16      | [Link](https://github.com/XingKong746/RedmiBook16_I5-1035G1_Hackintosh)                                                                 |                                                                                                             | `i5-1035G1` and `i7-1065G7` also work on the RedmiBook 14 II (same configuration)                                                    |
| Xiaomi RedmiBook 16 2024 (TM2305) | [Link](https://github.com/Mou7s/RedmiBook-16-2024-Hackintosh-EFI) | | i5-13500H / Iris Xe Metal 2 / OpenCore 1.0.8 |
| Redmi G 2020 | [Link](https://github.com/HarmonyHI/RedmiG2020-Hackintosh) | | i5-10200H + GTX 1650 / UHD 630 / Sequoia 15.8.3 + Windows dual boot |
| Redmi G 2022 | [Link](https://github.com/qukial/RedmiG2022-Hackintosh-EFI) | | i5-12450H + RTX 3050 / OpenCore EFI (repo contains EFI only) |
| RedmiBook Pro 15S 2021 (XMA2007-BJ) | [Link](https://github.com/cssn12333/RedmiBook-Pro-15S-2021-Hackintosh) [Link](https://github.com/akwangl/RedmiBook-Pro-15S-hackintosh) [Link](https://github.com/wahaha1024/redmibook-pro15s-hackintosh) | | Ryzen 5 5600H / RTL8852AE / NootedRed 1.2.4 / Sequoia 15.7.5 |
| RedmiBook Pro 14 2022 Ryzen (6800H) | [Link](https://github.com/wzh4869/RedmiBook-Pro14-2022-Ryzen-Hackintosh) [Link](https://github.com/copws/RedmiBookPro2022-Ryzen-Hackintosh-EFI) | | 680M Metal / 120Hz internal display / Tahoe 26.7.2<br />copws 6600H build: Radeon 660M patched iGPU kext / Tahoe 26.7 (25G229) |
| RedmiBook Pro 14 2021 Ryzen Edition (5500U) | [Link](https://github.com/740941097zcy-bot/redmibook-pro-14-5500u-hackintosh) | | Ryzen 5 5500U / Vega 7 / NootedRed / Tahoe 26.7.3 |
| RedmiBook Pro 15 2022 (i5-12450H) | [Link](https://github.com/XingKong746/RedmiBook15Pro22_I5-12450H_Hackintosh) | | i5-12450H / UHD GT1 48EU / RTX 2050 / Sequoia & Tahoe |
| Redmi Book Pro 15 2023 | [Link](https://github.com/Yiozolm/EFI) | | nullarc native mode |
| Xiaomi Book Pro 14 2022 TM2117 | [Link](https://github.com/duzizoulai/TM2117-Hackintosh) | | i5-1240P / 16GB / Samsung 2880×1800 OLED SDC416A 90Hz (GXT7863 touchpad) / Iris Xe 8086:46A6 (WhateverXe 0.9.0-s0ix + Graphics 0.4.6 + AMFIAnchor 0.1.2 / Metal 2) / AX211 ForbiddenItlwm 0.8.0 (no 6GHz) / TGLDmic 0.6.0 / S0ix sleep / OC 1.0.8 / Tahoe 26 / MacBookPro16,1 |

### Intel

| Model                                            | Repository                                                                                                                           | Guide                                                                                                     | Notes                                                |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------- |
| Comet-Lake | [Link](https://github.com/adam-za/Comet-Lake-Opencore-EFI) |  | OpenCore | Core I5 |
| Intel N95 | [Link](https://github.com/Awjii/N95-Sonoma-Hackintosh) | | Sonoma / OC 1.0.8 / UHD iGPU |
| AIGO-X99M-D3-MAX | [Link](https://github.com/Sanqing678/AIGO-X99M-D3-MAX-Hackintosh) |  | OpenCore | Xeon |
| Colorful B860M | [Link](https://github.com/Sanqing678/Colorful-B860M-Arrow-Lake-Hackintosh) |  | OpenCore | AMD Radeon RX 6950 |
| Intel DH67GD, DH67BL, <br />DH67CF, DH67CL motherboards | [Link](https://github.com/RehabMan/Intel-DH67XX-DSDT-Patch)                                                                        | [Link](https://www.tonymacx86.com/threads/guide-intel-dh67xx-with-hd3000-using-clover-uefi-hotpatch.233257/) | Intel DH67GD, DH67BL, <br />DH67CF, DH67CL motherboards |
| JGINYUE-X99M-PLUS-D4 for 26 | [Link](https://github.com/woshinibaba6666/JGINYUE-X99M-PLUS-D4-OpenCore-EFI-for-macOS-26) |  | OpenCore |
| r5235 | [Link](https://github.com/jcreed69/Steam-Deck-MacOS-sequoia-Opencore-EFI-Working) |  | OpenCore |
| ryzen | [Link](https://github.com/mikigal/ryzen-hackintosh) |  | OpenCore | Threadripper |
| OEM-HN-B85 | [Link](https://github.com/Sanqing678/OEM-HN-B85-Hackintosh) |  | OpenCore | Xeon | Intel HD Graphics |
| magicbook-x14 tahoe | [Link](https://github.com/GurLabs/magicbook-x14-hackintosh-tahoe) |  | OpenCore | i5-10210U | Intel UHD Graphics |
| NEC-PC-MKL31CZG4 | [Link](https://github.com/Sanqing678/NEC-PC-MKL31CZG4-Hackintosh) |  | OpenCore | i5-8400T | Intel UHD Graphics |
| Q1HY | [Link](https://github.com/yonzilch/EFI-Q1HY-OpenCore-Hackintosh) |  | OpenCore | AMD Radeon RX 6750 |
| Main Z690 | [Link](https://github.com/adambaylin21/EFI-Hackintosh) |  |  |
| LIFEBOOK U939 | [Link](https://github.com/Acheng-0552/Fujitsu-LIFEBOOK-U939-B-Hackintosh) |  | OpenCore | i5-8265U |
| Surface Pro 3                                       |                                                                                                                                    |                                                                                                              |                                                     |
| Surface Pro 4                                       | [Link](https://github.com/Neil-Steven/SurfacePro4-Hackintosh) [Link](https://github.com/bigsadan/surface-pro-4-hackintosh-10.14.3) [Link](https://github.com/Afanyiyu/surface-pro-4-hackintosh-big-sur) [Link](https://github.com/xiaoliutalk/Surface_Pro_4_Hackintosh) | [Link](https://github.com/Neil-Steven/SurfacePro4-Hackintosh/blob/master/README.md) [Link](https://github.com/Afanyiyu/surface-pro-4-hackintosh-big-sur/blob/master/README.md)                         | surfacePro 4                                        |
| Surface Pro 6                                       | [Link](https://github.com/molie34/Surface-Pro-6-macOS) [Link](https://github.com/stefanospin7/surface-pro-6-hackintosh-tahoe)                                                                             | [Guide](https://github.com/molie34/Surface-Pro-6-macOS)                                                       |                                                     |
| Surface Pro 9 | [Link](https://github.com/gavish124/Surface-Pro-9-Hackintosh) | | Iris Xe + patched WhateverXe 0.8.5 / AirportItlwm early build / Tahoe 26.7.1 |
| Surface Pro 11 (Intel) | [Link](https://github.com/SForeKeeper/BigSurf-OSS) | | 120Hz internal screen + VRR / Tahoe (iGPU driver collection BigSurf) |

### Other

| Model                     | Repository                                                                            | Guide                                                                     | Notes                                                                                                        |
| ---------------------------- | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| avita liver v-14 |  |  |  |
| Clevo NH50RA | [Link](https://github.com/Tang1124/Clevo-NH50RA-Hackintosh) | | |
| Clevo NH5x/NH70 | [Link](https://github.com/MichaelPan1026/Clevo-NH50-NH70-Hackintosh) | | |
| Clevo P950HR                 | [Link](https://github.com/MegaCookie/Clevo-P950HR-Hackintosh)                       |                                                                              | Clevo P950HR, guessed                                                                                           |
| xpfiy | [Link](https://github.com/Thatskycat/opencore-xpfiy) |  | OpenCore |
| erying | [Link](https://github.com/qq91235832-bit/hackintosh-erying) |  | OpenCore |
| Tahoe-Drive-Icons-Pack | [Link](https://github.com/kgp-macPro/Tahoe-Drive-Icons-Pack) |  | OpenCore |
| restore | [Link](https://github.com/supermarsx/opencore-restore) |  | OpenCore |
| Rapid Tool | [Link](https://github.com/JeoJay127/RapidEFI-Tool) |  | OpenCore |
| QuickEFI | [Link](https://github.com/QuickEFI/QuickEFI) | | OpenCore / EFI config and bootloader generator (Flutter, Windows x64 + macOS universal) |
| OCE-Build | [Link](https://github.com/Qonfused/OCE-Build) |  | OpenCore |
| Esprimo Q958 | [Link](https://github.com/5T33Z0/Fujitsu-Esprimo-Q958-Hackintosh-OpenCore) |  | OpenCore |
| for B450 | [Link](https://github.com/n4zguu1/Rayzen-dGPU-B450-hackintosh) |  | OpenCore |
| My | [Link](https://github.com/osayko/My-Hackintosh) |  |  |
| Hackintosh-EFI | [Link](https://github.com/kirito489/Hackintosh-EFI) |  |  |
| Hasee Hellfire X6                | [Link](https://github.com/gaofeicm/DiYuHuo-X6-MacOS-Mojave-10.14.3-Hackintosh)      |                                                                              |                                                                                                             |
| Hasee King Kong GTX                 | [Link](https://github.com/Sherlockouo/Hackintosh)                                   |                                                                              |                                                                                                             |
| Thunderobot 911 Air          | [Link](https://github.com/athlonreg/Thunderobot-911-Air-i7-9750h)                   |                                                                              |                                                                                                             |
| Thunderobot 911 Air2         | [Link](https://github.com/athlonreg/Thunderobot-911-Air-i7-9750h)                   |                                                                              |                                                                                                             |
| ThundeRobot Hackintosh kit         | [Link](https://github.com/athlonreg/Thunderobot-Hackintosh)                         |                                                                              |                                                                                                             |
| Airbook stylish edition i5-6200U (Mojave) | [Clover link](https://github.com/nabaonan/airbook-6200u-efi/tree/master)  [OC link](https://github.com/nabaonan/airbook-6200u-efi/tree/oc) | [Guide](https://juejin.cn/post/6983945097658253320)  | Recommended Wi-Fi card: [DW1820A](https://blog.daliansky.net/DW1820A_BCM94350ZAE-driver-inserts-the-correct-posture.html)  OC 0.7.2 OS: 10.14.6 |
| Airbook stylish edition i5-6200U (Catalina) | [Link](https://github.com/nabaonan/airbook-6200u-efi/tree/catalina) |  | OC: 0.7.2 OS: Catalina 10.15.7 |
| Airbook stylish edition i5-6200U (Big Sur) | [Link](https://github.com/nabaonan/airbook-6200u-efi/tree/bigsur) |  | OC: 0.7.2  OS: Big Sur 11.5.1 |
| Airbook stylish edition i5-6200U (Monterey) | [Link](https://github.com/nabaonan/airbook-6200u-efi/tree/monterey) | | OC: 0.7.5  OS: Monterey 12.0.1 and above |
| Airbook stylish edition i5-6200U (Ventura) | [Link](https://github.com/nabaonan/airbook-6200u-efi/tree/ventura) | | OC: 0.8.3  OS: Ventura 13.0 and above |
| Tongfang GI5CN5E                 | [Link](https://github.com/rodgomesc/AVELL-G1513-FOX-7-TONG-FANG-GI5CN5E-HACKINTOSH) |                                                                              |                                                                                                             |
| GPD P2 MAX                   | [Link](https://github.com/Azkali/GPD-P2-MAX-Hackintosh)                             |                                                                              |                                                                                                             |
| MSI barebone ProBox23          | [Link](https://github.com/Twilightlee/MSI_ProBox23_hackintosh)                      |                                                                              |                                                                                                             |
| MaiBenBen_Damai5             | [Link](https://github.com/jasminebd/MaiBenBen-Damai5)                               |                                                                              | Maibenben Damai 5                                                                                               |
| TIMI A7S (TM2037)           | [Link](https://github.com/WillisVine/TIMI-A7S-Hackintosh-OpenCore) | | Ryzen 7 5800H / Vega 8 (NootedRed) + RTX 3060 power-off / AX200 / ALC256 layout 11 / OC 1.0.8 |
| Sony VAIO pro13              | [Link](https://github.com/raydoom/hackintosh-sony-vaio-pro13)                       |                                                                              |                                                                                                             |
| Sony VAIO SVS1512X9E/SVS1512X9EB | [Link](https://github.com/huhugh221/Efi-Hackintosh-SVS1512X9E-B-VAIO) | | |
| Sony VAIO Fit 15 (SVE1711) | [Link](https://github.com/Lost-Entrepreneur439/vaio-fit-15-hackintosh) | | i5-3337U / HD 4000 + GT 735M disabled / BCM43142 (Wi-Fi not working) / Catalina 10.15 |
| Terrans Force/Devil Rays DR7 | [Link](https://github.com/Jie2GG/Hackintosh-Devil-Rays-DR7)                         |                                                                              | Terrans Force                                                                                                    |
| MONSTER Tulpar T7 V20.1      | [Link](https://github.com/sutsurup/MONSTER-Hackintosh)                              | [Link](https://github.com/sutsurup/MONSTER-Hackintosh/blob/master/README.md) |                                                                                                             |
| One-Netbook OneMix3 Pro           | [Link](https://github.com/lulujyc/OneMix3Pro-OpenCore)                              |                                                                              |                                                                                                             |
| Panasonic Let's Note CF-SZ5       | [Link](https://github.com/waldoxhm/Panasonic_CF-SZ5_SZ5PDYVS_hackintosh_EFI)        |                                                                              |                                                                                                             |
| Machenike F117B1                | [Link](https://github.com/Lusior/F117B-Hackintosh)                                  |                                                                              |                                                                                                             |
| Terrans Force T5                  | [Link](https://github.com/jojo176/TerransForce-T5SKYLAKE-67SH1-Hackintosh-OpenCore) |                                                                              |                                                                                                             |
| Terrans Force X599 first edition           | [Link](https://github.com/WarsFeng/P750ZM-Hackintosh)                               |                                                                              | Related to Clevo P750ZM                                                                                             |
| FUJITSU Fujitsu S762          | [Link](https://github.com/hongweizhu163/Hackintosh-EFI-for-FUJITSU-S762)            |                                                                              |                                                                                                             |
| Fujitsu LIFEBOOK U9311/F (FMVU3403) | [Link](https://github.com/ppphp2218/hackintosh-fujitsu-lifebook-u9311) | | i5-1145G7 / Iris Xe 9A49 / **custom-built WhateverXe kext 0.8.7 (with HDMI EDID sanitization patch) + WhateverXe Graphics 0.4.6** / Sequoia 15.8.2 / OC 1.0.5 / MacBookPro15,4 / external HDMI full-screen color corruption fixed (`-wex-hdmi-rgb8`) / EM7430 cellular data + SMS / NVMe TRIM / bilingual (CN-EN) troubleshooting archive |
| 51nb X210 ThinkPad third-party motherboard  | [Link](https://github.com/lulujyc/51nb-X210-Hackintosh)                             |                                                                              |                                                                                                             |
| CHUWI Minibook               | [Link](https://github.com/THEDEVIOUS1/CHUWI-MINIBOOK-HACKINTOSH) [Link](https://github.com/maxexcloo/minibook-x-n150-hackintosh)                    |                                                                              |                                                                                                             |
| Chuwi CoreBookX 14 | [Link](https://github.com/weachy/CoreBookX-14-Hackintosh) | | |
| Haier Y11C              | [Link](https://github.com/HussainTaj-W/haier-y11c-efi-oc-hackintosh-big-sur)        |                                                                              |                                                                                                             |
| 51nb T70 ThinkPad third-party motherboard  | [Link](https://github.com/51nbT70CLOVER/51nb-T70-Hackintosh)                         |                                                                              |                                                                                                             |
| Medion Erazer P7647 | [Link](https://github.com/axemre/OpenCore-Medion-Erazer-P7647) | | |
| Infinix INBook X1 | [Link](https://github.com/devboloji/Infinix-Hackintosh-Guide-Opencore_INBook_X1_XL11_i3-) | | |
| Mechrevo Jiaolon-76Q | [Link](https://github.com/top1Ashier/Mechrevo-Jiaolong-76Q-Hackintosh) | | AMD Ryzen 7 5800h |
| 123123123 | [Link](https://github.com/DonGamer9107/123123123) |  | OpenCore |
| TECNO MEGABOOK K15SDA | [Link](https://github.com/mur44ev/my-awesome-tecno-15sda-amd) | | AMD platform / Windows backlight fix |
| CELSIUS J5012 | [Link](https://github.com/ljzxzxl/fujitsu-celsius-j5012-efi) |  | OpenCore |
| H3C MegaBook 14 | [Link](https://github.com/yuanshuai2017/H3C-MegaBook-Hackintosh) | | Core Ultra 5 228V / Arc 130V Metal 3 / 2.8K 120Hz OLED / Tahoe 26.7.3 |
| Google Pixelbook Go | [Link](https://github.com/FangHaoLin-daxia/PixelbookGo-Hackintosh) [Link](https://github.com/o2606063-cyber/pixelbook-go-macos12-hackintosh) [Link](https://github.com/o2606063-cyber/pixelbook-go-macos26-hackintosh) | | coreboot / EFI14-26 needs OCLP-Mod for Wi-Fi |
| Panasonic Let's Note CF-SV1 | [Link](https://github.com/Audrey-cn/sv1-hackintosh) | | i5-1135G7 / Iris Xe 80EU / WhateverXe / Tahoe 26 |
| Microsoft Surface Laptop 4 | [Link](https://github.com/Rulez777/Surface-Laptop-4-Tahoe-Hackintosh) | | Bootloader built on Windows, Tahoe / S0ix patches |
| Unowhy Y13 | [Link](https://github.com/3CatSpam/mojave-unowhy-y13) | | Celeron N4120 / UHD 600 / GeminiLake accel / Mojave |
| TECNO MEGABOOK T15DA | [Link](https://github.com/Valed01/TECNO-MEGABOOK-T15DA-Hackintosh) | | Ryzen 5 5560U / Vega 7 (NootedRed 0.8.10)/ Sequoia 15.6.1 |
| Lenovo Yoga Slim 7x (Snapdragon X Elite) | [Link](https://github.com/sqlsec/Snapdragon-Hackintosh) [Link](https://github.com/Humboldt-Zh/Snapdragon-Hackintosh-iCloud-Fix) [Link](https://github.com/iicto/Lenovo-Yoga-Slim-7x-83ED-X1E-macOS27-Hackintosh) [Link](https://github.com/ZoroHasaky/Hackintosh-Latitude-7455) | | Snapdragon X Elite Oryon 12-core / Adreno X1-85 / boot macOS 27.3 directly from UEFI (ARM Hackintosh) |
| Metaphyuni MetawiseBook (7840H) | [Link](https://github.com/beiqi7/METAPHYUNI-MetawiseBook-7840H-Hackintosh) | | Ryzen 7 7840H / Radeon 780M / Tahoe 26 / OC 1.0.8 |
| ASUS Vivobook 14 Snapdragon X1407QA | [Link](https://github.com/FlintyLemming/snapdragon-hackintosh-x1) | | Snapdragon X (Adreno X1-85 lineage) / macOS 27.3 direct UEFI boot |
| Snapdragon 8 Elite tablet | [Link](https://github.com/mccding/Snapdragon8Elite-Hackintosh) | | Snapdragon 8 Elite tablet / macOS 27 native zero-translation Metal |
| Axioo Hype 7 AMD X8 | [Link](https://github.com/ItzNeyruu/hype7amdx8-hackintosh) | | Ryzen 7 6800H / Radeon 680M Metal 3 (RembrandtGPU + RBAMDFramebuffer)/ MT7921 / Tahoe 26.7.3 / MacBookPro16,2 |
| Eve V 2017 | [Link](https://github.com/widmonstertony/Eve-V-2017-Hackintosh) | | Core m3-7Y30 / HD 615 / 8GB / 2880×1920 internal display (logical 1440×960 60Hz) / Metal 3 / SecureBootModel=Disabled / OC 1.0.8 / Tahoe 26.7.4 / MacBookPro16,2 |
| Acer Swift 14 AI (Snapdragon X Elite) | [Link](https://github.com/zhitongblog/acer-swift14-ai-hackintosh) | | Snapdragon X Elite X1E-78-100 / 32GB / macOS 27 bare-metal bring-up (based on sqlsec/Snapdragon-Hackintosh) |
| Surface X2 (Snapdragon X2 Elite) | [Link](https://github.com/teyuu5757/Surface-X2-Hackintosh) | | Snapdragon X2 Elite / pure native EL2 (XNU runs directly on EL2, no hypervisor) / macOS 27 |


#### NVIDIA models (laptops)

| Model | Link | GPU | Notes |
| --- | --- | --- | --- |
| Legion Y7000P IRX10 | [UNDERDOG07](https://github.com/UNDERDOG07/hackintosh-lenovo-legion-y7000p-irx10) | RTX 5060 | i9-14900HX / Sequoia |
| Lenovo R7000P 2025 | [WuChen33417](https://github.com/WuChen33417/Lenovo-R7000P-2025-Hackintosh-EFI) | RTX 5060 | Ryzen 9 8940HX / Tahoe |
| Y9000P IRX9 | [ndh0408](https://github.com/ndh0408/Hackintosh-Y9000P) | RTX 4060 | i9-14900HX / Sequoia |
| Legion Y7000P IRX10 (MT7925 + trackpad) | [Cube-geometric](https://github.com/Cube-geometric/Hackintosh-Legion-Y7000P-IRX10-EFI-with-MT7925-and-Trackpad) | RTX 5060 | i9-14900HX / MT7925 Wi-Fi card + Goodix trackpad |
| Lenovo Y9000P 2024 | [VerveVertex](https://github.com/VerveVertex/Lenovo-Legion-Y9000P-2024-Hackintosh-EFI) | RTX 4060 | i9-14900HX / trilingual EFI |
| Legion Y9000P 2025 (IAX10H/83F5) | [Link](https://github.com/wsjj-official/EFI-2025Y9000P) | RTX 5070 Ti Laptop | Ultra 9 275HX / Arrow Lake iGPU disabled / BE200 / Sequoia 15.8 + Tahoe 26.7 / 4 EFIs (78WW+83WW dual BIOS) |
| Y540-17IRH | [JungyoKim](https://github.com/JungyoKim/Y540-17IRH-TAHOE) | GTX 1660 Ti | Tahoe / NullMoth driver build |
| Legion Y7000P 2020H | [H-Dynamite](https://github.com/H-Dynamite/Y7000P-2020H-RTX2060-macOS-Sequoia) | RTX 2060 | Guide to driving the internal panel from the dGPU |
| Razer Blade 18 | [jixx-choi](https://github.com/jixx-choi/Razer-Blade-18-2024-Hackintosh) | RTX 4080 | macOS Tahoe |
| Acer Nitro V15 | [ravaloot](https://github.com/ravaloot/Acer-Nitro-V15-Hackintosh) | RTX 4050 | AMD Ryzen / NullMoth 2.5.4 + NMIntelFB / Metal |
| Razer Blade 16 (2023) | [widmonstertony](https://github.com/widmonstertony/Razer-Blade-16-Hackintosh) | RTX 4090 Laptop | i9-13950HX / macOS Tahoe 26.7.1 |
| ROG GU603ZM | [pubglite55](https://github.com/pubglite55/ROG-GU603ZM-Hackintosh) [Link](https://github.com/ARMINCHEN789/Rog-Zephyrus-M16-GU603ZM-Hackintosh) [Link](https://github.com/bo1uo-L/ROG-Zephyrus-M16-GU603ZM-Hackintosh) | RTX 3060 | Zephyrus M16 / Sequoia; bo1uo-L: i7-12700H / dGPU-only 165Hz / Tahoe 26.7.5 / Metal 4 |
| OMEN 8f06 | [xiaoyizpast](https://github.com/xiaoyizpast/Hackintosh-OMEN-8f06) [Game-5040](https://github.com/Game-5040/hackintosh-hp-8f06-macos26) | RTX 5060 / 5070 | Ryzen 9 9955HX / Tahoe |
| MECHREVO GM5AR5E | [jiangshi27](https://github.com/jiangshi27-source/MECHREVO-JiguangE-SeriesGM5AR5E-macOS15-EFI) | RTX 4050 | i5-12450H / Sequoia |
| Dell G15 5530 | [rodgod-rr](https://github.com/rodgod-rr/Dell-G15-5530-Hackintosh) | RTX 4050 | i5-13450HX / Tahoe |
| Dell G15 5511 | [Wetgoto](https://github.com/Wetgoto/Dell-G15-5511-macOS-15-EFI) | RTX 3060 | i7-11800H / Sequoia |
| Lenovo 3785 (i7-14650HX) | [Link](https://github.com/s17765152890-gif/Hackintosh-2-i7-14650HX-RTX4070TiSUPER) | RTX 4070 Ti SUPER | i7-14650HX / RTX 4070 Ti SUPER / Tahoe 26.7.3 / OC 1.0.9 / AX201 |
| Clevo (i7-14650HX chassis) | [Link](https://github.com/LL-fan/Clevo-i7-14650HX-RTX4070-Hackintosh-EFI) | RTX 4070 | i7-14650HX / RTX 4070 Laptop / Tahoe 26.7.4 / OC 1.0.8 |
| HP Victus 15 fa2xxx | [utsabzz](https://github.com/utsabzz/HP-Victus-15-EFI-Sequoia) | RTX 4050 | Muxless / Sequoia |
| HP Victus 15 fa0xxx | [TrDiTu](https://github.com/TrDiTu/Hackintosh-victus-15-fa0xxx-i7-12650H) [IbadS17](https://github.com/IbadS17/OpenCoreLab) | RTX 3050 Ti | i7-12650H / Tahoe |
| ASUS TUF A14 | [LiamZhaofor](https://github.com/LiamZhaofor/asus-tuf-a14-fa401uu-hackintosh) [Link](https://github.com/tianang051-art/ASUS-FA401UU-Tahoe-EFI) | RTX 4050 | Ryzen 7 8845H / Sequoia + Tahoe 26.7.3 (sleep unavailable / 780M not driven) |
| Gigabyte Gaming A16 | [ductruongvu23](https://github.com/ductruongvu23/hackintosh-gigabyte-a16) | RTX 5050 | i7-13620H / Tahoe |
| Acer AN515 | [CGR-MIX](https://github.com/CGR-MIX/AN515-macOS-Tahoe) | RTX | Tahoe |
| Mechrevo Aurora X | [YSKeLi](https://github.com/YSKeLi/MECHREVO-JIGUANG-Hackintosh-EFI) | RTX 5060 | i7-13700HX / hybrid graphics |
| Mechrevo Jiaolong | [gqm321](https://github.com/gqm321/macos15-rtx5070-jiaolong) | RTX 5070 | Ryzen 9 7845HX / MUX / QEMU + bare metal |
| MECHREVO Yilong 15 Pro | [Link](https://github.com/edge07cjy-svg/MECHREVO-Yilong-15-Pro-Hackintosh-EFI) | RTX 4060 Laptop | Ryzen 7 8845H / RTX 4060 Laptop direct GPU / Tahoe 26.7.3 (SMBIOS scrubbed) |
| MSI GF63 Thin 9SCX | [nvsaim](https://github.com/nvsaim/mothbridge-630) | GTX | Muxless / UHD 630 |
| MSI Crosshair 16 HX D14VFKG | [Amanyous](https://github.com/Amanyous/MSI-Crosshair16HX-D14VFKG-EFI) | RTX 4060 Laptop | i7-14700HX / dGPU mode (hybrid untested) / Tahoe 26.7.3 / MacBookPro16,2 / EFI based on NullMoth 1401, sleep/wake issues |
| OEMN15 1082TX | [Shadowjavis](https://github.com/Shadowjavis/OEMN15-1082TX_Hackintosh_EFI) | RTX 2070 | i5-9750H / OMEN5 |
| ROG Strix SCAR17 | [0xJunpeng](https://github.com/0xJunpeng/ROG-Strix-SCAR17-Hackintosh-EFI) | RTX 3060 | i9-12900H / Tahoe / Metal 4 |
| ASUS ROG Strix FX607VJ | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-NOTEBOOK-ASUS-ROG-STRIX-FX607VJ-CORE-5-210H-RTX-3050-20261111-PUBLIC) | RTX 3050 6GB | Core 5 210H / Tahoe |
| Legion Y7000P IRX10 (detailed) | [xavierbe278](https://github.com/xavierbe278/legion-y7000p-irx10-83nn-hackintosh) | RTX 5060 | i9-14900HX / OC 1.0.9 / 20+ pitfalls documented |
| Y7000P IRX10 trackpad | [xavierbe278](https://github.com/xavierbe278/legion-y7000p-irx10-touchpad-voodooi2c) | — | Goodix GXTP5100 + VoodooI2C |
| ThundeRobot Lie Ren R15 | [zhouzt0121](https://github.com/zhouzt0121/Hunter-R15-13650HX-Hackintosh-EFI) | RTX 4060 | i7-13650HX / HM770 / everything works except sleep |
| ASUS TUF FA607PI | [Souitou-iop](https://github.com/Souitou-iop/Hackintosh-FA607PI-Driver) | RTX 4070 | Ryzen 9 7940HX / Tahoe |
| COLORFUL P16 23 (MU5104) | [Link](https://github.com/2484351960-dot/colorful-p16-23-sequoia-efi) | RTX 4060 Laptop | i7-13620H / NullMoth + NullMothSafe rescue entry / Sequoia 15.8.3 / OC 1.0.9 |
| Legion Pro5 16IRX9 | [Ammarrrrrrr](https://github.com/Ammarrrrrrr/legion-pro5-hackintosh) | RTX 5060 | Sequoia / NullMoth |
| GTX 1650 | [buidi2004](https://github.com/buidi2004/gtx1650-nullmoth-macos) | GTX 1650 | Turing TU117 / AMD Renoir / Sequoia |
| RTX 2070 Super | [soumarcelino](https://github.com/soumarcelino/nvidia-macos-driver-RTX-2070-SUPER) | RTX 2070 Super | NullMoth driver support |


### More laptop models

| Model     | Repository                                 | Guide | Notes                                                                  |
| ------------ | ---------------------------------------- | -------- | --------------------------------------------------------------------- |
| **More models** | [Link](https://github.com/sqlsec/clover) |          | Quoted from a repository previously maintained by guangguang                                            |
|              | [Link](https://zhih.me/hackintosh/#/)    |          | By DiZao: **[one-key-hidpi](https://github.com/xzhih/one-key-hidpi)** |

## ARM / Android Tablet

| Model | Repository | Guide | Notes |
| --- | --- | --- | --- |
| OPPO Pad Mini (OPD2515) | [Link](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) | | SM8845P / Adreno 825 / 8.8" 2.5K 144Hz OLED / native macOS 27.3 |
| OnePlus Pad 2 Pro (OPD2413) | [Link](https://github.com/yzddmr6/onepluspad-2pro-macos) | | Snapdragon 8 Elite / Adreno 830 / macOS 27.3 (26C62) / TurnipMetal |
| Xiaomi Pad 8 Pro (piano) | [Link](https://github.com/lenzhang/UniXNU-xiaomipad8pro) | | SM8750 / Adreno 830 / macOS 27.3 k27 EL1 Gunyah |
| Xiaomi Pad 6S Pro (sheng) | [Link](https://github.com/UniXNU/UniXNU-sheng) | | SM8550 / Adreno 740 / macOS 27 (in progress) |
| LenovoXiaoxin Pad Pro GT (TB710FU) | [Link](https://github.com/limingerf/UniXNU-tb710fu) | | SM8650Q-AB / clean macOS 27 bring-up |
| OnePlus Pad 3 Pro (iceland / OPD2513) | [Link](https://github.com/zhangxucheng018/UniXNU-iceland) | | SM8850P / macOS 27 (arm64e) |
| Xiaomi Pad 6S Pro (sheng) 3-OS cold boot | [Link](https://github.com/mccding/UniXNU-xiaomipad6spro) | | SM8550 / macOS 27.3 + Debian + HyperOS cold boot |
| OnePlus Pad Pro (caihong / OPD2404) | [Link](https://github.com/breezeczz/UniXNU-caihong) [Link](https://github.com/xin1104/oneplus-pad-pro-macOS) | | SM8650 / Adreno 750 NativeMetal 16 KiB; China OPD2404 fully verified on hardware (144Hz + USB-C dual external displays + magnetic keyboard and stylus) |
| Samsung Galaxy Tab S8 (SM-X700) | [Link](https://github.com/Jakjjeong/UniXNU-gts8wifi) | | Snapdragon 8 Gen 2 / macOS 27.3 (experimental) |
| Xiaomi Pad 5 (nabu) | [Link](https://github.com/Lux12138/unixnu-nabu) | | SM8250-AC / Adreno 660 / XNU built via GitHub Actions |
| OPPO Pad Mini (OPD2515)iPadOS arm64e | [Link](https://github.com/nansi00/UniXNU-opd2515) | | SM8845P / iPadOS 27 arm64e (UniXNU Format-2) |
| Lenovo Legion Y700 Gen 4 (TB322FU) | [Link](https://github.com/miaoyu114514-coder/Y700-macOS) | | SM8750P / touch · dual USB-C · audio · backlight |
| Xiaomi Pad 7 / POCO Pad X1 (uke) | [Link](https://github.com/TongHuaQWQ/macOS-ForUke) [Link](https://github.com/TongHuaQWQ/UniXNU-uke-macOS) | | SM7675 / Adreno 732 / 16K macOS 27.3 |
| Xiaomi Pad 7S Pro (violin / XRING O1) | [Link](https://github.com/liang1228/UniXNU-violin) | | XRING O1 / UniXNU port |
| Xiaomi Pad 6 Max 14 (pad6max / yudi) | [Link](https://github.com/a414339491-source/xiaomi-pad6max-macos) | | SM8475 / Adreno 730 / 120Hz / macOS 27.3 |
| OnePlus Pad 4 (iceland / SM8850) | [Link](https://github.com/mzakamin-hub/UniXNU-iceland) | | SM8850 / macOS 27.3 |
| Xiaomi Pad 6 Pro (liuqin) | [Link](https://github.com/verssionhack/UniXNU-liuqin) | | SM8475 / macOS 27.3 |
| Xiaomi Pad 5 Pro Wi-Fi (elish) | [Link](https://github.com/hpadmx/UniXNU-elish) | | SM8250-AC / iPadOS bring-up |
| OPPO Pad Mini (OPD2515)Alor | [Link](https://github.com/Axiang-dev/UniXNU-opd2515) | | SM8845P / UniXNU board port |
| Xiaomi Pad 6 Pro (liuqin) iPadOS | [Link](https://github.com/document97/UniXNU-liuqin) | | SM8475 / iPadOS port |
| Xiaomi Pad 5 Pro Wi-Fi (elish) XNU | [Link](https://github.com/elish-XNU/UniXNU-elish) | | SM8250-AC / XNU·iPadOS 17 |
| LenovoXiaoxin Pad Pro 12.7 2025 (TB375FC) | [Link](https://github.com/liimagination/UniXNU-tb375fc) | | MT6897 / macOS 27.3 Desktop |
| Lenovo Legion Y700 Gen 3 (TB321FU) | [Link](https://github.com/Nothing1024/y700-gen3-macos) | | SM8650P / macOS 27.3 arm64e |
| Lenovo Legion Y700 Gen 5 (TB323FU) | [Link](https://github.com/juniorWee/y700-gen5-macos) [Link](https://github.com/simonpham/legion-y700-gen5-macos) | | SM8850P / 165Hz / macOS 27.3 |
| Lenovo Legion Y700 Gen 4 (TB322FC) | [Link](https://github.com/chenyuhao0628/legion-y700-gen4-macos) | | SM8750P / bare-metal macOS 27.3 bring-up |
| Lenovo Legion Y700 Gen 4 (TB322FC) 26C5035r | [Link](https://github.com/5aaee9/tb322fc-unixnu-macos) | | SM8750P / macOS 27.3 (26C5035r) |
| Xiaomi Pad 6 Max 14 (yudi) UniXNU | [Link](https://github.com/Jones119/UniXNU-yudi) | | SM8475 / Adreno 730 |
| Lenovo Legion Y700 Gen 2 (TB320FC) | [Link](https://github.com/epiloguess/UniXNU-asphalt) | | SM8475 / macOS 27.3 |
| Lenovo Xiaoxin Pad Pro GT (TB710FU) dual boot | [Link](https://github.com/ZHUYAOXI/tb710fu-dualboot) | | SM8650Q-AB / Android 16 + macOS 27.3 dual boot |
| LenovoXiaoxin Pad Pro GT 13 (TB378FC) | [Link](https://github.com/liub33960-svg/xiaoxin-gt13-tb378fc-macos) | | SM8750P / Adreno 830 / macOS 27.3.1 (26C91) native + 80 GiB stock ZUXOS dual system / TurnipMetal v1.3.0 |
| OPPO Pad 5 Pro (OPD2511) | [Link](https://github.com/qqraise/OPPO-Pad-5-Pro-macOS) | | SM8850P / Adreno 840 / 13.2" 3392x2400 144Hz / macOS 27.3 source-only port (Format 2, zero binaries) |
| Xiaomi Pad 7 Pro (muyu) | [Link](https://github.com/yehua123-oos/UniXNU-muyu-pad7pro-verynew) | | SM8635 / Adreno 735 / iPadOS 27.0.1 arm64e (Metal desktop + Wi-Fi verified) |
| Lenovo Legion Y700 Gen 1 (TB-9707F) | [Link](https://github.com/Atu12138/UniXNU-tb9707f) | | SM8250-AC Snapdragon 870 / iPadOS 17.7.11 / 128GB dual-slot UFS dual-boot |
| Huawei MatePad 11 (DBY-W09) | [Link](https://github.com/cccccccjz/dby-w09-macos27) | | SM8250 / Adreno 650 / macOS 27.3 (offline bring-up, locked bootloader not flashable yet) |
| Amazon Fire HD 8 2020 (onyx) | [Link](https://github.com/frost-1256/onyx-unixnu) | | MT8168 / iOS 16.7.16 / 800x1280 touchscreen / non-destructive microSD install |

### ARM / Android Tablet Related Resources

| Model | Repository | Guide | Notes |
| --- | --- | --- | --- |
| CrossDarwin / macOS-ForSheng | [Link](https://github.com/CrossDarwin/macOS-ForSheng) | | Xiaomi Pad 6S Pro (sheng) macOS 26.5 tested |
| unixnu-huanmeng (sheng workspace) | [Link](https://github.com/zus12873/unixnu-huanmeng) | | sheng macOS 27.3 bring-up docs · scripts · multi-repo sync |
| mipad-dp-touch (Mi Focus stylus) | [Link](https://github.com/InYvn/mipad-dp-touch) | | Mi Focus Stylus Pro DP-in touch adapter |
| mipad2mac (stylus input) | [Link](https://github.com/L245T/mipad2mac) | | Xiaomi Pad 9 Pro Max DP-in stylus HID adapter |
| UniKeys (on-screen keyboard) | [Link](https://github.com/witheredAd/UniKeys) | | UniXNU iPadOS-style multi-touch on-screen keyboard |
| jreey-xiaomipad8pro build guide | [Link](https://github.com/JreeyPang/jreey-xiaomipad8pro-macos27-3) | | Xiaomi Pad 8 Pro WSL2 native macOS 27.3 build guide |
| sheng-macos-cn306-guide (6S Pro tested) | [Link](https://github.com/YF-97/sheng-macos-cn306-guide) | | Xiaomi Pad 6S Pro CN 12GB macOS 27.3 tested guide |
| UniXNU (org main repo) | [Link](https://github.com/UniXNU/UniXNU) | | ARM device macOS support framework |
| NativeMetal | [Link](https://github.com/UniXNU/NativeMetal) | | Adreno Metal driver |
| AdrenoMetal | [Link](https://github.com/UniXNU/AdrenoMetal) | | Adreno Metal |
| Adreno740 | [Link](https://github.com/UniXNU/Adreno740) | | Adreno 740 |
| uefi-sheng | [Link](https://github.com/UniXNU/uefi-sheng) | | sheng UEFI |
| Ath12kWifi | [Link](https://github.com/UniXNU/Ath12kWifi) | | Qualcomm Wi-Fi |
| QcomBaseband | [Link](https://github.com/UniXNU/QcomBaseband) | | Qualcomm baseband |
| UniXNU-fuxi | [Link](https://github.com/UniXNU/UniXNU-fuxi) | | fuxi device |
| DarwinBoot | [Link](https://github.com/UniXNU/DarwinBoot) | | boot |
| ArmCpu | [Link](https://github.com/UniXNU/ArmCpu) | | ARM CPU |
| GopFramebuffer | [Link](https://github.com/UniXNU/GopFramebuffer) | | GOP framebuffer |
| ArmVirtPlatform | [Link](https://github.com/UniXNU/ArmVirtPlatform) | | ARM virtual platform |

### ARM Single-Board Machines

macOS projects on ARM single-board machines such as Raspberry Pi (bare metal, native):

| Model | Repository | Guide | Notes |
| --- | --- | --- | --- |
| Raspberry Pi 5 | [Link](https://github.com/Cam396/ProjectMalum) | | macOS 27.2.1 native · VideoCore VII Metal acceleration · Xcode + iPhone Simulator tested · ★976 |
| Raspberry Pi 4 | [Link](https://github.com/Inokinoki/xnu-bcm2711-hackintosh) | | XNU (xnu-8796) port · forked from xnu-bcm2837 |

### Laptop resources

| **Laptop resources**   |                                                |                                                              |                                                              |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
|                      | **hotpatch**                                   |                                                              |                                                              |
| P-little             | [Link](https://github.com/daliansky/P-little)  | `Clover` device hotpatch                                | A ThinkPad patch set by Xianwu, just starting to upload, stay tuned               |
| OC-little            | [Link](https://github.com/daliansky/OC-little) | `OpenCore` device hotpatch                              | Thanks: @Xianwu                                                  |
|                      | **Trackpad**                                     |                                                              |                                                              |
| VoodooI2C-PreRelease |                                                | Touch device DSDT patch addendum                                       | Made by [Bat.bat](https://github.com/williambj1)                 |
| GenI2C               | [Link](https://github.com/williambj1/GenI2C)   | Generates an SSDT trackpad hotpatch so `VoodooI2C` works  |                                                              |
|                      | **Wi-Fi cards**                                   |                                                              |                                                              |
| Recommended Wi-Fi cards         | **MiniPCIe** slot (recommended: BCM4352HMB, DW1510)     | **Broadcom**: BCM94322HM8L, Asus BCM94352, AzureWave AW-CE123H, AzureWave AW-NB290H, DW1510, DW1520, DW1550, | **Qualcomm**: DW1515, DW1705, AR5BHB92, AR5BHB112; the AR9285 chip is no longer supported in 10.14 |
|                      | **PCIe** slot                                  | **Broadcom**: BCM94331CD, BCM94322MC, [BCM94360CD](https://hackintosher.taobao.com) | **Qualcomm**: AR5BXB72, AR5BXB92, AR5BXB112                      |
|                      | **M.2** slot                                   | **Broadcom**: BCM94352Z (AE), DW1560, DW1830<br />BCM94350Z (AE)/[DW1820A](https://hackintosher.taobao.com)<br />BCM94360Z3 / [BCM94360Z4](https://hackintosher.taobao.com) |                                                              |
|                      | **USB** Wi-Fi card                               | **Realtek series**                                                 | [Link](https://github.com/chris1111/Wireless-USB-Adapter-Clover) [Link](https://github.com/chris1111/Wireless-USB-OC-Big-Sur-Adapter) [Link](https://github.com/ozzylac/RTL8852AU-macOS) |

## Desktops

## AMD Ryzen

| **Desktop**                           | Repository                                                     | Guide                                                     | Notes                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| AMD Vanilla OpenCore               | [Link](https://github.com/AMD-OSX/AMD_Vanilla)               | [Link](https://blog.csdn.net/qq_43547885/article/details/105687341) | Generic AMD install patches                                             |
| AMD Ryzen install guide                 | [Link](https://github.com/MrNegativeTW/Ryzen-Hackintosh-Tutorial) [Link](https://github.com/doesprintfwork/Intel-AMD-Hackintosh-Guide) | [Link](https://mtwstudio.gitbook.io/ryzentosh/)              | Works with `10.12` `10.13` `10.14`                                |
| ASRock B450 Gaming-ITX/ac          | [Link](https://github.com/LemoFire/OpenCore-ASRock-B450-Gaming-ITX-ac) |                                                              |                                                              |
| ASRock B450M Pro4                  | [Link](https://github.com/dr03m/ASRock-B450M-Pro4-USB-Patch) [Link](https://github.com/Dr-Dreams/ASROCK-B450M-PRO4-HACKINTOSH) |                                                              |                                                              |
| ASRock B450M Steel Legend          | [Link](https://github.com/marcustut/Hackintosh)              |                                                              |                                                              |
| ASRock B660M ITX-AC          | [Link](https://github.com/TalkMu/OpenCore-ASRock-B660m-ITX-AC)                                                            |                                                              |                                                              |
| ASRock Fatal1ty B450 Gaming K4     | [Link](https://github.com/X-c0d3/EFI_Opencore_Catalina)      |                                                              |                                                              |
| ASRock H470M ITX                   | [Link](https://github.com/FTWH/asrock-h470m-itx-opencore-i5-10500-RX5700-EFI) |                                                              |                                                              |
| Asrock X399m Taichi                | [Link](https://github.com/cmd2001/X399m-Taichi-Ryzen-Threadripper-2970wx-RX550-Monterey-Opencore) |                                                              | AMD Ryzen Threadripper 2970wx                                |
| ASRock x570M Pro4                  | [Link](https://github.com/kriskbx/ryzentosh)                 |                                                              | RX 5700XT<br />                                              |
| ASRock X570 taichi                 | [Link](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              |                                                              |
| ASRock X570 Phantom Gaming ITX/TB3 | [Link](https://github.com/aluveitie/RyzenMacPro) [Link](https://github.com/radianttap/EFI-ASRock-X570-ITX-iMacPro1-1)<br />[Link](https://github.com/bassrock/opencore-efis) |                                                              | AMD Ryzen 9 3900X<br />Sapphire Radeon RX 5500<br />Supports `Big Sur` |
| Asus M5A97                         | [Link](https://github.com/andrerds/efi-big-sur-mb-asus-M5A97) |                                                              | AMD FX6300                                                   |
| Asus Prime A320M-K                 | [Link](https://github.com/ZaRdEc22/Hackintosh-Ryzen-7-EFI) [Link](https://github.com/PawanKumar-Dev/hackintosh-amd)   |                                                              | Link 2: Ryzen 5 1600 + GTX 1650 (NullMoth 3.2 Metal 3) / Wi-Fi self-recovery / 15.8.3 |
| Asus ROG STRIX B350-I GAMING       | [Link](https://github.com/vsnotme/B350I-EFI-opencore)        |                                                              |                                                              |
| Asus B350 Plus                     | [Link](https://github.com/mikigal/ryzen-hackintosh) [Link](https://github.com/Salcedoandrew/RYZEN-OPENCORE-0.5.9) |                                                              | AMD Ryzen 7 1700/MSI RX Vega 64                              |
| Asus ROG B450-E                    | [Link](https://github.com/rice512/ROG-STRIX-B450-E-GAMING-OpenCore) |                                                              |                                                              |
| Asus ROG STRIX B450-F              | [Link](https://github.com/nqcshady/rog-strix-b450f-opencore) |                                                              |                                                              |
| Asus ROG Strix B450-F Gaming       | [Link](https://github.com/Mattis-Schulte/hackintosh-catalina) |                                                              |                                                              |
| Asus Prime B450M-A                 | [Link](https://github.com/hwangmin88/macOS-Asus-Prime-B450M-A) |                                                              |                                                              |
| Asus Rog Strix B450-I              | [Link](https://github.com/fuermosi777/hackintosh-asus-b450i-oc) [Link](https://github.com/willza3/macOS-strix-B450i) |                                                              |                                                              |
| Asus ROG Strix B450-I GAMING       | [Link](https://github.com/solosoyfranco/macOS-nVidia-strix-B450i) |                                                              |                                                              |
| Asus TUF B450M                     | [Link](https://github.com/Pai2Chen/OpenCore-Asus-TUF-B450M-Plus-Gaming) [Link](https://github.com/maomingyang1314/MACOS--AMD-3700X-TUFB450-ROG5700XT-) |                                                              |                                                              |
| Asus TUF B450 TUF PRO Gaming       | [Link](https://github.com/maomingyang1314/MACOS--AMD-3700X-TUFB450-ROG5700XT-) |                                                              |                                                              |
| Asus TUF B450-Plus Gaming          | [Link](https://github.com/arg0dev/Ryzen-R7-2700-3800x-macOS-Stable-EFI-Repository) |                                                              |                                                              |
| Asus ROG STRIX B550-A GAMING       | [Link](https://github.com/jerryhan77/asus-strix-b550-a-opencore) |                                                              |                                                              |
| Asus ROG Strix B550-F Gaming       | [Link](https://github.com/FloridaMan7588/MacOS-efi)          |                                                              |                                                              |
| Asus Rog Strix B550i               | [Link](https://github.com/huukhai/hackintosh-rog-b550i) [Link](https://github.com/tahmid-H/Asus-ROG-B550I-EFI) |                                                              |                                                              |
| Asus TUF Gaming B550M-Plus         | [Link](https://github.com/ahmetdereli/Hackintosh-Opencore-Asus-TUF-Gaming-B550M-Plus-WI-FI-RX570) [Link](https://github.com/LuckyDeepSea/Hackintosh-ASUS-TUF-GAMING-B550M-PLUS-WIFI-II-5600X-RX6800XT-OpenCore-EFI) [Link](https://github.com/Purple-CSGO/Hackintosh-OpenCore-B550M-TUF-PLUS-WIFI-MacOS-EFI) or [R5-5600-550M-RX6600-6750GRE](https://github.com/goozyshi/RYZENTOSH-5600-550M-RX6600-6750GRE)|                                                              |                                                              |
| GALAX B550M (R5 5600G + RX 6700 XT) | [Link](https://github.com/Budhycc/OpenCore-GALAX-B550M-R5-5600g-RX-6700-XT-Hackintosh) | | 5600G APU + RX 6700 XT / Sequoia |
| Lenovo ThinkCentre M75s Gen 2 | [Link](https://github.com/erico-ngadianto/Lenovo-M75s-Gen2-Hackintosh) | | Ryzen 7 PRO 4750G / Vega 8 (NootedRed)/ ALC623 / Sequoia 15.8.5 / OC 1.0.9 / RyzenHV 0.7.8 |
| Asus ROG CROSSHAIR VI HERO         | [Link](https://github.com/YWQBX/RyzenProEFI)                 |                                                              |                                                              |
| Asus Crosshair VIII Hero           | [Link](https://github.com/steeve/ryzentosh)                  |                                                              |                                                              |
| Asus X470 Pro                      | [Link](https://github.com/danielskowronski/BigSur_Hackintosh_on_ASUS_X470-PRO) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-E Gaming       | [Link](https://github.com/ezaul/EFI-Asus-ROG-X570-E)         |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-F Gaming       | [Link](https://github.com/JoHoop/ryzentosh-efi-big-sur)      |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus ROG Strix X570-I              | [Link](https://github.com/ChanceArthur/macOS-EFI-Asus-X570I) |                                                              |                                                              |
| Asus Strix GAMING X570-I           | [Link](https://github.com/reimertz/hackintosh-x570i-3950x) [Link](https://github.com/ChanceArthur/macOS-EFI-Asus-X570I) |                                                              | Ryzen 9 3950x/Reden Vega 64<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| Asus TUF Gaming X570               | [Link](https://github.com/hermanzhaozzzz/My-Opencore-EFI-for-AMD3900X-5700XT-TUF-x570-Hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus TUF X570 Gaming Plus          | [Link](https://github.com/MenschLennart/AsusTUFX570GamingPlusWIFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus PRIME X570-P                  | [Link](https://github.com/buzuddha/ASUS-X570-P-OpenCore-EFI) |                                                              |                                                              |
| Asus B350 Plus                     | [Link](https://github.com/mikigal/ryzen-hackintosh)          |                                                              | MSI GTX 1080 Gaming X                                        |
| Asus M5A97 LE R2.0                 | [Link](https://github.com/pexcn/hackintosh-amd)              |                                                              | AMD FX 6300/NVIDIA GTX 650                                   |
| Biostar Racing x370 gun            | [Link](https://github.com/evertonresende/EFI-BIOSTAR-RACING-X370-GTN-RYZEN5-2600-RX590) |                                                              |                                                              |
| Colorful CVN X570M GAMING PRO V14  | [Link](https://github.com/TroyJim/ryzen-x570-hackintosh)     |                                                              |                                                              |
| Gigabyte AB350 Gaming 1            | [Link](https://github.com/ThatsNiceGuy/ab350-gaming-hack)    |                                                              | AMD Ryzen 5 1600                                             |
| Gigabyte Aorus Pro wifi B450 MITX  | [Link](https://github.com/zarboz/Open-Core-GB-b450)          |                                                              |                                                              |
| Gigabyte B450M DS3H                | [Link](https://github.com/AbhijithGo/Hackintosh-BigSur-11.0.1-EFI) [Link](https://github.com/shivankpal/CatalinaEFI)<br />[Link](https://github.com/ctaetcsh/hackintosh/tree/master/Current-Hackintosh-Desktop) |                                                              |                                                              |
| Gigabyte B450M-S2H                 | [Link](https://github.com/fishaffair/b450m-s2h-catalina)     |                                                              |                                                              |
| Gigabyte B450M Aorus Elite         | [Link](https://github.com/ExodazTH/RyzenHackintosh) [Link](https://github.com/awesometic/hackintosh-gigabyte-x570-aorus-elite) |                                                              |                                                              |
| Gigabyte X399 Aorus Extreme        | [Link](https://github.com/SchmockLord/Hackintosh-Threadripper-1950x-Gigabyte-X399-Aorus-Extreme) |                                                              | Threadripper 1950x@4.0Ghz                                    |
| Gigabyte X399 Aorus Xtreme         | [Link](https://github.com/shahyar/opencore-x399-aorus-xtreme-threadripper) |                                                              |                                                              |
| Gygabyte B550i Aorus Pro AX        | [Link](https://github.com/aleixsr/Ryzentosh) [Link](https://github.com/masbroo69/OpenCore-EFI-for-Gigabyte-B550I-Aorus-Pro-AX)<br />[Link](https://github.com/radianttap/EFI-B550I-Aorus) |                                                              |                                                              |
| Gigabyte X570 I Arous Pro Wifi     | [Link](https://github.com/rexding97/AMD-Hackintosh-OpenCore6.1-EFI) |                                                              |                                                              |
| Gigabyte X570 AORUS PRO            | [Link](https://github.com/simon-fauconnier/ryzen-hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte X570 UD                   | [Link](https://github.com/MrInternauta/EFI_Ryzentosh)        |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte B660M Aorus Pro       | [Link](https://github.com/taruyato/b660m-aorus-pro-ddr4-hackintosh)        |                                                              | Recommended Wi-Fi card: BCM94360CD |
| MSI B350M MORTAR | [Link](https://github.com/VenenoSix24/MSI-B350M-MORTAR-Hackintosh-OpenCore-EFI) [Link](https://ivyris.top/feature/ocefi.html) | [Link](https://ivyris.top/feature/ocefi.html) | R5 5600 + RX 6750GRE<br />Generic AMD Ryzen + RX Radeon (Navi 2x supported, swap WhateverGreen for other GPUs)<br />Detailed guide in the link |
| MSI B450 GAMING PRO CARBON AC      | [Link](https://github.com/jinhaozcp/Hackintosh-Ryzen-MSI-B450-Gaming-Pro-carbon-ac) |                                                              | Ryzen 7 3700X / RX5700                                       |
| MSI B450M MORTAR                   | [Link](https://github.com/harpsword/hackintosh-ryzen)        |                                                              |                                                              |
| MSI B450M-A PRO MAX                | [Link](https://github.com/EraserCN/B450M-Hackintosh)       |                                                              |                                                              |
| MSI B450 TOMAHAWK MAX              | [Link](https://github.com/kasik96/B450-TOMAHAWK-MAX-RYZEN-5-3600-RX-570) [Link](https://github.com/bakedpotato191/ryzentosh)<br />[Link](https://github.com/bilal78619/Ryzen-7-3700x-Opencore-EFI) [Link](https://github.com/bakedpotato191/ryzentosh) |                                                              | Ryzen 5 3600 / RX570<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI B450 Tomahawk Max ATX AM4      | [Link](https://github.com/osx86-ijb/MSI-B450-Tomahawk-Max-Ryzen5-3600-macOS-BigSur) |                                                              |                                                              |
| MSI B350M Gaming Pro               | [Link](https://github.com/nghuunghiaa111/Hackintosh-IMac)    |                                                              | AMD Ryzen 5 1400<br />MSI RX580 8GB Armor                    |
| MSI B450I Gaming Plus AC           | [Link](https://github.com/portrayer/Hackintosh-Ryzen-MSI-B450I) [Link](https://github.com/delbertbeta/macOS-msi-b450i-OC)<br />[Link](https://github.com/Jasonzj/Hackintosh-EFI-Ryzen-MSI-B450I) |                                                              |                                                              |
| MSI B450M Gaming Plus Max          | [Link](https://github.com/lay870/EFI-Big-Sur)                |                                                              |                                                              |
| MSI B450M Mortar                   | [Link](https://github.com/heyxiaobai/MSI-B450m-MORTAR-Hackintosh) [Link](https://github.com/Cluas/MSI-b450m-OC) |                                                              | AMD R5 3600X / Sapphire RX 570<br />Dev branch supports `Big Sur`        |
| MSI B450M Mortar Max               | [Link](https://github.com/VanXNF/Hackintosh-Ryzen-3500X-MSI-B450M-Mortar-MAX) [Link](https://github.com/erhuoL/hackintosh-B450m-mortar-max)<br />[Link](https://github.com/mckarsi/opencore-efi) [Link](https://github.com/vince523/AMD_3A_Hackintosh_EFI)<br />[Link](https://github.com/Whosydd/MSI-B450m-Hackintosh-BigSur) [Link](https://github.com/dhruvanbhalara/b450-msi-mortar-max-hackintosh)<br />[Link](https://github.com/anokic/ryzen-hackintosh) [Link](https://github.com/tomseanmy/BigSur-2600xEFI) |                                                              |                                                              |
| MSI B450M PRO-VDH MAX              |                                                              |                                                              |                                                              |
| MSI B550 A-Pro                     | [Link](https://github.com/Shidil/opencore-5600x-B550)        |                                                              |                                                              |
| MSI MAG B550M MORTAR WIFI          | [Link](https://github.com/ybakime/Hackintosh-Opencore-MAG-MSI--B550M-MORTAR-WIFI-EFI) |                                                              |                                                              |
| MSI X370 Krait Gaming              | [Link](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              | 10.14.6                                                      |
| MSI X370 KRAIT GAMING              | [Link](https://github.com/yhl452493373/ryzen-hackintosh-efi) |                                                              |                                                              |
| MSI X399                           | [Link](https://github.com/lulujyc/MSI-X399-Gaming-Pro-Carbon-AC-1950X-Hackintosh-OpenCore-EFI) |                                                              |                                                              |
| MSI X470 Gaming Pro                | [Link](https://github.com/Przeblysk/MSI_X470_GAMING_PRO_AMD_2700X_NVIDIA_1070Ti_MacOS-High-Sierra) |                                                              | High Sierra 10.13.6 because of the Nvidia 1070 Ti           |
| MSI X470 Gaming Pro Carbon         | [Link](https://github.com/MaximumQuiet/ryzentosh)            |                                                              |                                                              |
| MSI X470 gaming PRO MAX            | [Link](https://github.com/wokilp/MSI_X470_GAMING_PRO_MAX-AMD-R5-2600-EFI) [Link](https://github.com/Cole987/EFI-MSI-X470-Monterey) |                                                              |                                                              |
| MSI MEG X570 ACE                   |                                                              |                                                              |                                                              |
| MSI MAG X570 TOMAHAWK WIFI         | [Link](https://github.com/theHari08/MSI-MAG-X570-TOMAHAWK-WIFI-Hackintosh) |                                                              |                                                              |
| MSI MPG X570 GAMING PLUS           | [Link](https://github.com/SuperY/OpenCore-EFI-for-MSI-MPG-X570-Gaming-Plus) |                                                              |                                                              |
| Asus ROG Strix B450-F Gaming       | [Link](https://github.com/Desousak/macOS-strix-b450F)        |                                                              |                                                              |
| MS-iCraft B550M WIFI               | [Link](https://github.com/wuwuwu223/Hackintosh-Opencore-MS-iCraft-B550M-WIFI-EFI) |                                                              |                                                              |
| Gigabyte B850 AORUS ELITE WIFI7 ICE + 9950X | [Link](https://github.com/geminigpt2-netizen/Gigabyte-aorus-B850-ryzen-9950x-hackintosh-efi) | | macOS Tahoe / MacPro7,1 / OC 1.0.8 |
| Ryzen 7 7500F + B650M-P | [Link](https://github.com/YiHoooong/7500F-b650m-p-Hackintosh) | | OpenCore EFI |
| Ryzen 7 9800X3D + Asus TUF X670E-PLUS WIFI | [Link](https://github.com/GeekyCoder7/Hackintosh-9800X3D-RTX5080) | | RTX 5080 16GB (NullMoth 3.4.1 Metal)/ MT7922 Wi-Fi 6 + BT + AirDrop / Tahoe 26.7.3 / OC 1.0.9 / MacPro7,1 |
| Ryzen 7 9700X + Radeon RX 9070 XT | [Link](https://github.com/S2340610/hackintosh-9700x-9070xt-efi) | | AM5 (MSI) / native RDNA 4 Metal 3 / RTL8125 2.5G / Tahoe 26.6.2 |


## Intel CPU series

### ASRock

| **Desktop (partial)**                   | Repository                                                     | Guide                                                     | Notes                                                         |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| ASRock B150M-HDV                   | [Link](https://github.com/Z-fly/ASRock-B150M-HDV-OpenCore-Hackintosh) |                                                              | In principle supports all 6th-9th gen Intel CPUs; adjust the iGPU yourself. Actively updated; similar builds can use it as a reference |
| ASRock deskmini 110                | [Link](https://github.com/suxiaogang/asrock-deskmini-110-hackintosh) |                                                              |                                                              |
| ASRock deskmini 310                | [Link](https://github.com/liminghuang/asrock_deskmini310_hackintosh) [Link](https://github.com/huangyanan/Hackintosh-EFI-for-deskmini-310-dw1820)<br />[Link](https://github.com/vainhope/Hackintosh-Deskmini310-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| ASRock deskmini H470               | [Link](https://github.com/lugeek/Asrock-Deskmini-H470-Opencore) [Link](https://github.com/SamCsquared/Deskmini-H470-Opencore-EFI) |                                                              |                                                              |
| Asrock deskmini H470m              | [Link](https://github.com/mirkcale/hackintosh_asrock_deskmini_h470) |                                                              |                                                              |
| ASRock B85 Pro4                    | [Link](https://github.com/VidocqH/Hackintosh-EFI-E3-1230v3-RX580) |                                                              | Intel Xeon E3-1230 v3                                        |
| ASRock B360-ITX/ac                 | [Link](https://github.com/jhelgert/hackintosh)               |                                                              |                                                              |
| ASRock B360M-HDV                   | [Link](https://github.com/RealKiro/Hackintosh)               |                                                              |                                                              |
| ASRock B360M Pro4                  | [Link](https://github.com/Joehaivo/hackintosh)               |                                                              |                                                              |
| ASRock Fatal1ty B360M              | [Link](https://github.com/osx86-ijb/ASRock-Fatal1ty-B360M-Performance-macOS-Catalina) |                                                              |                                                              |
| ASRock B365M                       | [Link](https://github.com/punjasin/Opencore-EFI-AsrockB365M) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B365M-ITX                   | [Link](https://github.com/imzhengziyi/ASRock-B365M-ITX-AC-opencore/releases) |                                                              |                                                              |
| ASRock B365M Pro4                  | [Link](https://github.com/andynvt/hackintosh-asrock-b365m-pro4-i7-8700-rx-580) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B460m HDV                   | [Link](https://github.com/aditnanda/EFI-Asrock-B460m-HDV-Core-i5-10400F) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B460M-ITX/AC                | [Link](https://github.com/ansonliao/Asrock-B460m-ITX-AC-OC-EFI) |                                                              |                                                              |
| ASRock B460M Pro4                  | [Link](https://github.com/yrambler2001/Hackintosh-Intel-i5-10600-iGPU-AsRock-B460M-Pro4) |                                                              | i5-10600 / iGPU<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASRock B460M Steel Legend          | [Link](https://github.com/ducnm9/Hackintosh-Intel-i5-10400-Asrock-B460M-Steel-Legend) [Link](https://github.com/VictorZheng1010/Hackintosh_EFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock B560M-HDV                   | [Link](https://github.com/kreactnative/asrock-b560-hdv-11400-rx-560-big-sur) |                                                              |                                                              |
| ASRock B560M-ITX                   | [Link](https://github.com/yohan8901/ASRock-B560M-ITX-Hackintosh) [Link](https://github.com/jalalabdulaziz/Asrock-B560M-ITX-ac) |                                                              |                                                              |
| ASRock B560 Steel Legend           | [Link](https://github.com/ExodazTH/ASROCK-B560-STEEL-LEGEND-INTEL-CORE-I5-11400-BIG-SUR) [Link](https://github.com/asumi233/Asrock-b560m-steel-6800xt-OC)<br />[Link](https://github.com/uranium81/hackintosh-intel-11th-gen) | [Link](https://github.com/uranium81/hackintosh-intel-11th-gen) | Link 3: i5-11600K+Nvidia Quadro K420                          |
| ASRock H410M-ITX/AC                | [Link](https://github.com/lishican/OpenCore6.4-EFI-AsRock-H410M-ITX-AC-i3-10100-igpu) [Link](https://github.com/vlazhuv/OpenCore-0.6.8-EFI-AsRock-H410M-ITX-AC-10500ES-iGPU) |                                                              |                                                              |
| ASRock H510M-HDV                   | [Link](https://github.com/Vincent3Hsia/ASRock-H510M-HDV-M.2-i5-10400-Hackintosh) |                                                              |                                                              |
| ASRock H61M-S1 Plus                | [Link](https://github.com/SanjayRavindran/HackintoshCatalina-Aug2020) |                                                              |                                                              |
| ASRock X99 Extreme3                | [Link](https://github.com/stefan2225/Asrock-X99-Extreme3-Opencore-Hackintosh) |                                                              |                                                              |
| ASRock X299                        | [Link](https://github.com/mohdropi/EFI-Catalina) [Link](https://github.com/mohdropi/EFI-BigSur) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock X299E-ITX/ac                | [Link](https://github.com/cmd2001/X299e-itx-ac-i9-7960x-RX5500-Monterey-Opencore/tree/master/EFI) |                                                              |                                                              |
| ASRock Z170 Gaming K4              | [Link](https://github.com/olwimo/EFI)                        |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z370M-ITX/ac                | [Link](https://github.com/Yellowpal/ASRock-Z370M-ITX-AC-OpenCore) |                                                              | OpenCore                                                     |
| ASRock Z370 Pro4                   | [Link](https://github.com/athlonreg/ASRock-Z370-Pro4-Hackintosh) [Link](https://github.com/apure123/asrock-z370pro4-hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z390M-ITX/ac                | [Link](https://github.com/chinalichen/ASRock_Z390M_ITX_Clover_EFI) [Link](https://github.com/jjrccop/ASRockZ390M-ITX-acHackintosh) |                                                              |                                                              |
| ASRock Z390M Pro4                  | [Link](https://github.com/XiongMing/ASRock-Z390M-Pro4-EFI)   |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z390 Extreme4 | [Link](https://github.com/teslia/hackintosh-opencore-efi-for-asrock-z390-extreme4) | | OpenCore |
| ASRock Z390 Phantom Gaming itx     | [Link](https://github.com/haiyang1992/Hackintosh-Opencore-Asrock_Z390_Phantom_Gaming_ITX) [Link](https://github.com/icyleaf/EFI-ASRock-Z390-Phantom-Gaming-ITX) [Link](https://github.com/bydavy/EFI-ASRock-Z390-Phantom-Gaming) <br />[Link](https://github.com/kcunanan/Jared-PC/) [Link](https://github.com/befuture/EFI-ASRock-Z390-Phantom-Gaming) [Link](https://github.com/ansonliao/EFI-ASRock-Z390-Phantom-Gaming-ITX) |                                                              | ASRock Z390 Phantom Gaming itx/ac                              |
| ASRock Z390 Phantom ITX            | [Link](https://github.com/zanderzhng/EFI_Asrock_Z390_Phantom_ITX) [Link](https://github.com/seanzhang98/ASRock-Z390-Phantom-ITX-OpenCore-Hackintosh-2020) |                                                              |                                                              |
| ASRock Z490M ITX/ac                | [Link](https://github.com/Lorys89/ASROCK_Z490M-ITX-AC) [Link](https://github.com/Old-Black-Dog/Hackintosh-ASRock-Z490M-ITX-ac) [Link](https://github.com/huijiewei/ASRock-Z390m-ITX-ac-Opencore)<br />[Link](https://github.com/ruibeard/OpenCore-ASRock-Z490M-ITX-ac) |                                                              |                                                              |
| Asrock Z490M Pro4m                 | [Link](https://github.com/xuanquydsr/z490m-pro4-10700k-hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| ASRock Z490 ITX/TB3                | [Link](https://github.com/kreactnative/EFI-ASRock-Z490-ITX-TB3-RX580) |                                                              |                                                              |
| ASRock Z490 Phantom Gaming ITX/TB3 | [Link](https://github.com/papadiche/10900K-ASRock-Z490-Phantom-Gaming-ITX-TB3-RX-5600-XT) |                                                              |                                                              |
| ASRock Z490 Steel Legend           | [Link](https://github.com/sqlsec/AsRock-Z490-Steel-Legend-i7-10700)[Link](https://github.com/xiaoyaowx/Hackintosh-Z490-ASRock-Steel-Legend-Intel-10700) |                                                              | I7-10700 / Sapphire RX 5600XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASRock Z890I Nova WiFi             | [Link](https://github.com/akinwale/asrock-z890i-nova-wifi-efi) |                                                              |                                                              |
| ASRock Z690 PG Riptide | [Link](https://github.com/YBronst/Asrock-Z690-PG-Riptide) | | i7-12700KF / RX 5700 XT (needs ATI,Adder framebuffer) / OC + Clover / Tahoe 26.7.4 |
| ASRock B560M | [Link](https://github.com/QuanTrieuPCYT/ASRock-B560M-Pro4_Hackintosh) |  | OpenCore | i9-11900F | AMD Radeon RX 6600 |

### ASUS

| **Desktop (partial)**               | Repository                                                     | Guide | Notes                                                         |
| ------------------------------ | ------------------------------------------------------------ | -------- | ------------------------------------------------------------ |
| Asus B85 Pro Gamer             | [Link](https://github.com/xl120022/ASUS-B85PG-E3-RX570-MAC10.15) |          | e3-1231v3 / rx570                                            |
| Asus B85MG | [Link](https://github.com/samleong123/i5-4570-B85MG-HD4600-BigSur-Opencore-EFI) | | i5-4570 |
| Asus P8H61-M LX3 | [Link](https://github.com/thincen/H61-i3-3220-GTX650-EFI) | |  |
| Asus P8P67 EVO | [Link](https://github.com/Qraxin/Asus-P8P67-OpenCore-EFI) | | i7-2600k |
| ASUS ROG MAXIMUS Z790 HERO + 14600KF | [Link](https://github.com/ARMINCHEN789/ASUS-ROG-MAXIMUS-Z790-HERO-OpenCore-Hackintosh) | | RX 6900 XT (spoofed as W6900X) / TB4 / Tahoe 26.7.3 |
| ASUS Chromebox CN62            | [Link](https://github.com/waldoxhm/asus-chromebox-cn62-guado-hackintosh) |          |                                                              |
| ASUS B250M                     | [Link](https://github.com/zsyshuyang/Hackintosh-EFI-For-ASUS-B250M-PLUS-i5-7500-RX580) [Link](https://github.com/laijingwei/CLOVER-EFI) |          |                                                              |
| ASUS PRIME B250M-K | [Link](https://github.com/amervelic/efi-b250m-k) | | |
| Asus EX-B460M-V5 | [Link](https://github.com/anhduong28/ex-b460m-v5-i5-10400-hackintosh) | | |
| Asus Prime H310I-M             | [Link](https://github.com/xLidoni/i3-8100-H310I-Hackintosh_OC) |          |                                                              |
| Asus Prime H310M-F R2.0 | [Link](https://github.com/hanandjun/Hackintosh-Pentium-G5420) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG Strix B360-i          | [Link](https://github.com/jiangwweie/ROG-B360I-EFI) [Link](https://github.com/NEEPUCS/Ausu-ROG-Strix-B360i-HACKINTOSH-OPENCORE-EFI) |          |                                                              |
| Asus TUF B360M-PLUS-S          | [Link](https://github.com/Zerah64/hackintosh_9400f_b360_vega56) [Link](https://github.com/swlfigo/HackintoshEFI) |          ||
| Asus TUF B360M-GAMING-PLUS          | [Link](https://github.com/secretandanon/hackintosh-asus-tuf-B360m-gaming-efi)  |          ||
| ASUS TUF B460M                 | [Link](https://github.com/SmallKi-d/ASUS-B460M-TUF-I5-10500ES-RX5700) [Link](https://github.com/SeanChan0901/ASUS-B460M-TUF-HACKINTOSH-OPENCORE-EFI) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Rog Strix B460-G Gaming   | [Link](https://github.com/huytbt/Hackintosh-Desktop-CometLake-B460G-Board-OpenCore) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus B460m Plus                | [Link](https://github.com/CasperNan/opencore-ASUS-B460m-plus-10400) |          | Intel 10400 / AMD 5500XT<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Asus ROG Strix B460-I          | [Link](https://github.com/jalalabdulaziz/ROG-Strix-B460-I) [Link](https://github.com/intihyan/OC-b460i-strix-i7-10700)<br />[Link](https://github.com/lqsahut/ROG_B460i_Hackintosh) [Link](https://github.com/roederja/asus-rog-strix-b460I-hackintosh) |          | I7-10700 / RX570<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Asus TUF Gaming B460M PLUS        | [Link](https://github.com/Swayyyyy/ASUS-TUF-GAMING-B460M-PLUS-RX570-Hackintosh-Opencore) [Link](https://github.com/lukeckt2/EFI-10400-B560m-TUF-WIFI) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Asus TUF GAMING B460M-PRO | [Link](https://github.com/SourceLink/ASUS-TUF-GAMING-B460M-PRO-RX570-Hackintosh-Opencore) | |  |
| Asus ROG STRIX B560-I GAMING WIFI | [Link](https://github.com/NOXCIS/OpenCore-ROG-B560I) | | |
| Asus TUF Gaming B560M PLUS | [Link](https://github.com/JoveYu/ASUS-TUF-GAMING-B560M-PLUS-WIFI-EFI) [Link](https://github.com/enexis1337/Hackintosh) | | i5-11400F + GTX 950 (OCLP) / Monterey / OC 1.0.8 |
| ASUS PRIME H610M-A + i5-12600KF + RX 6800 XT | [Link](https://github.com/MrWater233/Hackintosh-EFI-H610MA-12600KF-AX210-6800XT) | | i5-12600KF / RX 6800 XT (Navi 21) / AX210 / Tahoe 26.7.3 / OC 1.0.8 |
| Dell OptiPlex 3000 (i5-12500/UHD 770) | [Link](https://github.com/tuniren/optiplex-3000-uhd770-hackintosh) | | i5-12500 / UHD 770 / Sequoia 15.8.3 / Metal / HDMI 1080p60 / SSD boot without USB |
| Asus TUF Gaming B660M PLUS | [Link](https://github.com/Xmingbai/ASUS-TUF-GAMING-B660M-PLUS-Wi-Fi-D4-Hackintosh) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus H110M-C2 MoBo | [Link](https://github.com/mrmac189/OpenCore-H110M-HD530) | |  |
| Asus H170M-PLUS | [Link](https://github.com/riccardo4zan/Opencore-EFI) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus H370i                     | [Link](https://github.com/HuaHuaY/Hackintosh-H370i-Big-Sur-EFI) |          |                                                              |
| Asus ROG STRIX H370-I GAMING | [Link](https://github.com/HuaHuaY/Hackintosh-H370i-Big-Sur-EFI) | | |
| Asus ROG STRIX H370-F GAMING | [Link](https://github.com/ChengYen-Tang/ROG-STRIX-H370-F-GAMING-Hackintosh) | | |
| Asus Sabertooth z87            |             |          |                                                              |
| Asus Z97K 4980HQ               | [Link](https://github.com/efsg/ASUS-Z97K-4980HQ-Hackintosh)  |          | I7-4980HQ                                                    |
| Asus Z170 Deluxe | [Link](https://github.com/kushwavez/asus-z170-deluxe-clover-efi) | |  |
| Asus Z170-P                    | [Link](https://github.com/Sharlion/z170_6700k_hackintosh)    |          | ASUSZ170-P+6700K+RX470                                       |
| Asus Z170-Pro | [Link](https://github.com/DaveC96/HackintoshEFI) | |  |
| Asus Z170i Pro Gaming | [Link](https://github.com/jimpalompa/OpenCore-Asus-Z170i-Pro-Gaming) | | i5-6600K / RX 580 / HD 530 spoofed as HD 630 headless / Ventura 13 / SMBIOS iMac18,3 |
| Asus ROG Maximus X Hero Z370   | [Link](https://github.com/RainshawGao/Hackintosh) [Link](https://github.com/Urufu19/EFI-OPENCORE-BIG-SUR-ASUS-z370) |          | Vega 56 <br />Recommended Wi-Fi card: [DW1820A](https://hackintosher.taobao.com) / [BCM94360CD](https://hackintosher.taobao.com) |
| ROG Maximus XI Hero Wi-Fi M11H | [Link](https://github.com/ttdevs/EFI-Z390-ROG-MAXIMUS-XI-HERO-WIFI-i7-8700K) |          |                                                              |
| Asus ROG STRIX H370-I GAMING   | [Link](https://github.com/Autocrit/Asus-ROG-STRIX-H370-I-GAMING-Hackintosh-Guide) [Link](https://github.com/sheva007/H370i_RX580_OC0.6.1) |          | mini-ITX H370 motherboard                                    |
| Asus STRIX Z270-E              | [Link](https://github.com/BradenM/Hackintosh-7700k-R9_390-iGPU) |          | Asus STRIX Z270-E                                            |
| Asus ROG Strix Z270G Gaming    | [Link](https://github.com/marknotton/OpenCore-EFI)           |          |                                                              |
| Asus ROG Strix Z390-E          | [Link](https://github.com/xiedonghang/hackintosh) [Link](https://github.com/lbrdev/asus_z390e_opencore_hackintosh) |          | Intel i9-9900K + UHD 630 iGPU                                    |
| ASUS ROG STRIX Z390-E GAMING   | [Link](https://github.com/xinsui01/hackintosh_ASUS_ROG_Z390) [Link](https://github.com/xiedonghang/hackintosh) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ROG Z390-F Gaming | [Link](https://gitee.com/GMYmengyuan/Asus-ROG-STRIX-Z390-F-Gaming-EFI) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z390-I GAMING | [Link](https://github.com/imotoboy/EFI) [Link](https://github.com/iscaswcm/z390i-radeonvii-efi) | | |
| Asus Prime H410M | [Link](https://github.com/laijingwei/OpenCore-EFI) | |  |
| Asus Prime H410M-E | [Link](https://github.com/Erics-Lab/H410M-E-Opencore-0.6.5-EFI) | | |
| Asus Prime Z370-P              |  |          | `Force RGB mode (EDID override)`                                    |
| Asus PRIME Z390                | [Link](https://github.com/dhckdgjs/ASUS-PRIME-Z390-A-HACKINTOSH-Clover-iGPU-with-dGPU-UHD630-RX580) |          | ASUS-PRIME-Z390<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z390-A              | [Link](https://github.com/ErickAgrazal/hackinstosh-efi) [Link](https://github.com/DiZhou92/ROG-STRIX-Z490-G-WIFI-ASUS) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z390-P              | [Link](https://github.com/vastxie/ASUS-PRIME-Z390-P_i5-9600K_RX5500XT) [Link](https://github.com/igarashikenshin/Hackintosh-Asus-Prime-Z390P_i9-9900K_UHD630_DualScreens) <br />[Link](https://github.com/jhihhe/Hackintosh-Asus-Prime-Z390P_i9-9900K_UHD630_OpenCore-0.7.0) |          | i5-9600K + RX5500XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Prime Z390M PLUS          | [Link](https://github.com/Lyrance/ASUS-Prime-Z390M-PLUS-EFI) [Link](https://github.com/LHB6540/Asus-R414-Hackintosh-10.15.7)<br />  |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus TUF Z390-PLUS GAMING (WI-FI) | [Link](https://github.com/zpengcom/opencore-efi) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 AORUS PRO AX | [Link](https://github.com/zxyboy/i9-10850K-Z490-AORUS-PRO-AX) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z490-A              | [Link](https://github.com/yilmazca/intel-i9-10900K-Asus-prime-Z490A-hackintosh) [Link](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) |          | OC: Intel i9-10900K iGPU DP<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 A GAMING             | [Link](https://github.com/ngocdoan/hackintosh-z490-A-Gaming-10900k-5700) [Link](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-A Gaming | [Link](https://github.com/evenlinyf/hackintosh-EFI-Z490A-i710700k-5700xt) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG Here                  | [Link](https://github.com/kreactnative/EFI-z490-rog-hero-XII-10900k-bigSur) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-E          | [Link](https://github.com/taoche/Z490-E-Hackintosh) [Link](https://github.com/CaiMingFang/EFI-AsusZ490-E-i9-10900K-4060Ti-Hackintosh-Tahoe)          |          | i7-10700k + RX5700XT<br />CaiMingFang: i9-10900K + RTX 4060 Ti / Tahoe 26 / NullMoth<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIX Z490-F GAMING | [Link](https://github.com/ocean-bee/asus-strix-z490f-hackintosh) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG STRIZX Z490I          | [Link](https://github.com/jergoo/Hackintosh-ROG-STRIX-Z490I) |          | OC: i7-10700k + Radeon VII                                   |
| Asus ROG STRIX Z490-G WIFI     | [Link](https://github.com/DiZhou92/ROG-STRIX-Z490-G-WIFI-ASUS) [Link](https://github.com/tienthanght96/Asus-Rog-Z490-G-Hackintosh) [Link](https://github.com/LightFocus/ASUS-ROG-STRIX-Z490G-Hackintosh) |          |                                                              |
| ASUS Z490M Plus   | [Link](https://github.com/stevenliuit/Hackintosh-Intel-i7-10700k-ASUS-Z490m-plus-5500xt)          |          | INTEL® CORE™ i7-10700k + RX5500XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Z490 MAXIMUS XII FORMULA  | [Link](https://github.com/shijij/OSX_EFI_Asus_Z490_MAXIMUS_FORMULA) |          | i7-10700k + RX5700XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus TUF Z490 Plus             | [Link](https://github.com/horphi/Asus-TUF-Z490-Plus) [Link](https://github.com/raofeng/ASUS_TUF_Z490_PLUS_WIFI_EFI) [Link](https://github.com/Pureas7ar/ASUS-TUF-GAMING-Z490-PLUS-Hackintosh-EFI) |          | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus ROG MAXIMUS XIII HERO | [Link](https://github.com/Dave1482/Maximus-XIII-Hero-Z590-11900K-6800XT-OpenCore-EFI-Public) | |  |
| ASUS PRIME Z590-P | [Link](https://github.com/rafaelmaeuer/Asus-Z590-P-Hackintosh) [Link](https://github.com/jesuscastilla/hackintosh-Z590) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)<br />Link 2: i5-11600K + RX 5700 XT |
| ASUS ROG STRIX B760-I + RX 7900 XT | [leolivm](https://github.com/leolivm/ROG-STRIX-B760-I-RX7900XT-EFI) | | i7-13700K / Tahoe 26.7.1 / Vermilion acceleration |
| ASUS ROG STRIX B760-G Xiaochuixue | [Link](https://github.com/lvxianchao/hackintosh-efi-asus-rog-strix-b760-g) | | 12th-14th gen CPU / I226 Ethernet / Tahoe 26 / OC 1.0.5 |
| ASUS ROG Z590-A-Gaming-WIFI-II | [Link](https://github.com/cuihairu/ROG-STRIX-Z590-A-i910900K-RX6900XT-Hackintosh) | | i9-10900k + RX6900XT <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ROG STRIX Z690-A GAMING WIFI | [Link](https://github.com/cuihairu/ROG-STRIX-Z690-A-GAMING-WIFI-i513600KF-RX6600XT-Hackintosh) | | i5-13600kF + RX6600XT <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS ProArt Z690 CREATOR WIFI | [Link](https://github.com/cuihairu/ProArt-Z690-CREATOR-WIFI-W5700-i912900K-Hackintosh/blob/main/README.md) | | i9-12900K + W5700 <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus Prime Z690M Plus | [Link](https://github.com/Xmingbai/ASUS-Z690M-PLUS-hackintosh) | |  |
| ASUS TUF GAMING B760M-PLUS WIFI | [Link](https://github.com/cuihairu/TUF-GAMING-B760M-PLUS-WIFI-i714700KF-RX6950XT-Hackintosh) | | i7-14700kF + RX6950XT <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS PRIME Z790 P WIFI D4 | [Link](https://github.com/Fu-Yuxuan-hub/ASUS-PRIME-Z790-P-WIFI-D4-HACKINTOSH) | | |
| ASUS ProArt Z790 CREATOR WIFI | [Link](https://github.com/cuihairu/ProArt-Z790-CREATOR-WIFI-RX6950XT-i914900K-Hackintosh) | | i9-14900k + RX6950XT <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Z890 MAX GAMING WIFI7 | [Link](https://github.com/rodgomesc/hackintosh-z890-gaming-x-wifi7) | |  |
| Asus PRIME Z890M-PLUS WIFI | [Link](https://github.com/WT2072861996/EFI-ASUS-PRIME-Z890M-PLUS-WIFI-CORE-ULTRA-7-265K-open-core1.04) | |  |
| ASUS TUF GAMING Z890-PLUS WIFI | [Link](https://github.com/daliansky/ASUS-TUF-GAMING-Z890-PLUS-WIFI-Hackintosh) | | Core Ultra 7 265K / RTX 3060 (NullMoth 3.4.1) / native TB4 (Z890USB4) / Sequoia 15.8.1 / MacPro7,1 |
| ASUS PRIME Z890-P | [Link](https://github.com/serhiicherepanov/ASUS-PRIME-Z890-P-OPENCORE-EFI) | |  |
| Asus ROG Strix Z890-A Gaming WiFi S | [Link](https://github.com/alucard-dracula/hackintosh-intel-u7-265k-ASUS-ROG-STRIX-Z890-A-GAMING-WIFI-S) | |  |
| Asus X299 PRIME DELUXE II      | [Link](https://github.com/yifan-gu/hackintosh)               |          | i9 7980XE + Radeon VII<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Asus X299                      |      |          |                                                              |
| ASUS WS X299 SAGE/10G | [Link](https://github.com/kgp-macPro/HAO-X299) | | i9-7980XE + Radeon VII / HAO build of macOS 27 Golden Gate (experimental) |
| Asus ROG STRIX X299-E GAMING   | [Link](https://github.com/Fansaly/X299-STRIX-macOS)          |          | INTEL® CORE™ i7-7800X<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| ASUS Pro WS C621-64L SAGE | [Link](https://github.com/ENDlezZenith/Hackintosh-Epilogue-Mac-Pro-2019) | | Intel Xeon W-3275M + 2 * AMD Radeon Pro VII CrossFire support |
| Asus collection | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Desktop/ASUS) | |  |
| ASUS EX-B250M-V3 | [Link](https://github.com/kanhuiji100/Hackintosh-ASUS-EX-B250M-V3-i7-7700) | | i7-7700 / HD 630 DVI-D / ALC887 / RTL8111 / Sequoia 15.8.5 / OC 1.0.8 |


### Dell

| **Desktop (partial)**                           | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Dell ChengMing 3980                        | [Link](https://github.com/Triment/efi-hackintosh-chengming3980) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Dell ChengMing 3991                        | [Link](https://github.com/istarmeow/Hackintosh-Dell.ChengMing.3991-OpenCore.0.7.0-macOS.Big.Sur.11.4) |                                                              |                                                              |
| Dell Inspirion 3670                        | [Link](https://github.com/trunglemobiledev/oc_dell_inspiron_3670) |                                                              |                                                              |
| Dell Insprion 3881                         | [Link](https://github.com/H-Duy/Hackintosh-EFI)              |                                                              |                                                              |
| Dell OptiPlex 760                          |                                                              |                                                              |                                                              |
| Dell Optiplex 3046 SFF                     | [Link](https://github.com/JackCHENxx/Dell-Optiplex-3046-MFF-hackintosh-EFI) |                                                              |                                                              |
| Dell OptiPlex 3050                         | [Link](https://github.com/Leif160519/Dell-OptiPlex-3050-EFI) [Link](https://github.com/fgprodigal/Optiplex-3050-EFI-OC)<br />[Link](https://github.com/mxltxt/Dell-OptiPlex-3050-OC-EFI) |                                                              |                                                              |
| Dell OptiPlex 3070                         | [Link](https://github.com/bfrorum10/DELL-3070-MFF-Catalina-10.15.6-OC-0.5.9) [Link](https://github.com/zzkenkashjzz/Dell3070SFF-EFI-OpenCore)<br />[Link](https://github.com/pdff/Hackintosh-Dell-Optiplex3070SFF) [Link](https://github.com/ifantasyw/dell-3070mff-efi) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 3080                         | [Link](https://github.com/ifantasyw/dell-3080mff-efi) [Link](https://github.com/ChunixZ/dell-optiplex-3080mff-opencore) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 5040                         | [Link](https://github.com/PeckishLeopard/OPTIPLEX-5040-Catalina-Big-Sur-EFI) |                                                              |                                                              |
| Dell Optiplex 5060MFF                      | [Link](https://github.com/uouuou/OpenCore_DELL_5060MFF_EFI)  |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 5070mff                      | [Link](https://github.com/WingLim/Dell-Optiplex-5070mff-Hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)<br />MicFix:[Link](https://github.com/WingLim/MicFix) |
| Dell OptiPlex 5050 Micro | [Link](https://github.com/5T33Z0/Dell-Optiplex-5050-Micro-OpenCore) | | OC 1.0.9 / macOS 14.7.5~26.x |
| Dell Optiplex 7010                         | [Link](https://github.com/Abbasm234/Dell_Optiplex_7010_Opencore0.6.5_EFI) [Link](https://github.com/karam-araby/dell-optiplex-7010-bigsur-EFI-Open-Core-0.6.6) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell Optiplex 7020 SFF/MT                  | [Link](https://github.com/zearp/OptiHack)                    |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 7040                         | [Link](https://github.com/optiplex-osx/Dell-OptiPlex-7040-Clover-EFI) [Link](https://github.com/monaive/DELL-OptiPlex-7040-Clover) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com)      |
| Dell OptiPlex 7050                         | [Link](https://github.com/kuaima/Dell-OptiPlex-7050-Clover-EFI) [Link](https://github.com/linkev/Dell-Optiplex-7050-Micro-Hackintosh) [Link](https://github.com/danibutnotdani/OptiPlex-7050-Hackintosh) | [Link](https://github.com/linkev/Dell-Optiplex-7050-Micro-Hackintosh) | i7-7700 / HD 630 / Sequoia |
| Dell OptiPlex 7060<br />Dell OptiPlex 7070 | [Link](https://github.com/W-MS/OptiPlex-7060and7070-Catalina) [Link](https://github.com/Jianhua-Wang/DELL-Optiplex-7060-7040-Clover)<br />[Link](https://github.com/webleon/Hackintosh-OptiPlex-7060-MFF) |                                                              | Increase DVMT to 64M `setup_var 0x8DC 0x2`; 96M is not supported.<br />Never use 0x3 or run this command on other models. Supports Catalina.<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell OptiPlex 7060 Micro                   | [Link](https://github.com/binwan-dev/Hackintosh-OC-Dell-Optiplex-7060-Micro) |                                                              |                                                              |
| Dell OptiPlex 7080 MFF                     | [Link](https://github.com/jerryhan77/dell-optiplex-7080mff-opencore) [Link](https://github.com/webleon/Hackintosh-OptiPlex-7080-MT) |                                                              |                                                              |
| Dell OptiPlex 7080 MT                      | [Link](https://github.com/webleon/Hackintosh-OptiPlex-7080-MT) |                                                              |                                                              |
| Dell OptiPlex 7090 Micro                   | [Link](https://github.com/hazur84/Hackintosh-Optiplex7090) |                                                              | i3-10305 / UHD 630 / Ventura 13.7.8 / OC 1.0.8 |
| Dell OptiPlex 9020M                        | [Link](https://github.com/mingcheng/dell-optiplex-9020m-hackintosh) [Link](https://github.com/JimLee1996/Hackintosh_OptiPlex_9020)<br /> [Link](https://github.com/W-MS/OptiPlex-9020-Catalina) [Link](https://github.com/chencaidy/Hackintosh-OC-Optiplex-9020M)<br />[Link](https://github.com/daliansky/Dell-OptiPlex-9020M-Hackintosh) |                                                              | Disable MSR 0xE2 (i.e. cfg lock) `setup_var 0xDA2 0x00`<br /> Increase DVMT to 96M `setup_var 0x263 0x03`<br /> Link 3 supports  Catalina<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell PowerEdge T30                         | [Link](https://github.com/cstrouse/Dell-PowerEdge-T30-Hackintosh) |                                                              |                                                              |
| Dell Precision 3240                        | [Link](https://github.com/billzhong/dell-precision-3240-compact-hackintosh) [Link](https://github.com/billzhong/dell-precision-3240-compact-hackintosh) |                                                              | i5 10500 / 10600                                             |
| Dell Pricision 3520                        | [Link](https://github.com/sdh0618/Pricision-3520-EFI-Catalina) |                                                              |                                                              |
| Dell Precision T3610                       | [Link](https://github.com/cstrouse/Dell-T3610-Hackintosh)    |                                                              |                                                              |
| Dell Precision T3620                       | [Link](https://github.com/fivestrong/Hackintosh-Dell-Precision-T-3620) |                                                              |                                                              |
| Dell Precision M4800                       | [Link](https://github.com/hansyao/Hackintosh_Monterey_M4800) |                                                              |                                                              |
| Dell Precision 7520                        | [Link](https://github.com/TECHNIKVERBOT/Dell-Precision-7520-OpenCore) |                                                              |                                                              |
| Dell Vostro 3267                           | [Link](https://github.com/Drovosek01/hackintosh_DELL_Vostro_3267_i5-6400/blob/master/docs/ENG/README.md) |                                                              |                                                              |
| Dell Vostro 3669                           | [Link](https://github.com/daliansky/Dell_Vostro_3669_Hackintosh) |                                                              |                                                              |
| Dell Vostro 3470                           | [Link](https://github.com/sunnycityf/Dell-Vostro-3470-OpenCore-EFI) [Link](https://github.com/X15964623340/Dell-Vostro-3470-Hackintosh) |                                                              |                                                              |
| Dell Vostro 3681                           | [Link](https://github.com/wjx0912/dell_3681_hackintosh_opencore) |                                                              | i7-10700 + intel AX210                                       |
| Dell XPS 8940                              | [Link](https://github.com/daniyo27/XPS8940-OpenCore)         |                                                              | May also work with  Dell G5 5090 Gaming Desktop<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Dell XPS 8940                              | [Link](https://github.com/LongTaiJun/Dell-XPS-8940-Hackintosh) |                                                              |                                                              |

### Gigabyte

| **Desktop (partial)**                | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Gigabyte GB-BXi5H-4200 motherboards     | [Link](https://github.com/RehabMan/Gigabyte-BRIX-s-DSDT-Patch) | [Link](https://www.tonymacx86.com/threads/guide-gigabyte-brix-using-clover-uefi-gb-bxi5h-4200-gb-bxi5-4570r-gb-bxi7-4770r.261710/) | Gigabyte GB-BXi5H-4200 motherboards                                  |
| Gigabyte B85-HD3                | [Link](https://github.com/lttztt/B85-i5_4590-HACKINTOSH-Clover-EFI) |                                                              | i5-4590 / RX570                                              |
| Gigabyte GA-B85M-D3H            | [Link](https://github.com/zbum/EFI_OC)                       |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Designare | [Link](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z390-DESIGNARE-i9-9900K-32GBRAM-2TBSSD-4TBHDD-RX-580-8GB-WIFI-BCM94360-20261116-PUBLIC) | | i9-9900K / UHD 630 + RX 580 / QuickSync |
| Gigabyte GA-B150-DS3H           | [Link](https://github.com/Mr-he199696/I7-7700-GA-B150-DS3H-RX570) |                                                              |                                                              |
| Gigabyte B150M-VP               | [Link](https://github.com/migftw/Skylake-Hackintosh-Catalina) |                                                              |                                                              |
| Gigabyte B250M-D3H              | [Link](https://github.com/beyondgary/Hackintosh_i5-7500_B250_HD630_EFI) |                                                              |                                                              |
| Gigabyte B365M AORUS            | [Link](https://github.com/BenjaminZWQ001/AORUS-B365M-EFI)          |                                                              |                                                              |
| Gigabyte B360M AORUS PRO        | [Link](https://github.com/liangzhenduo0608/hackintosh-efi) [Link](https://github.com/HoracePeng/hackintosh-b360m-opencore)<br />[Link](https://github.com/FFFFOX/Gigabyte-B360M-Aorus-Pro-Hackintosh-EFI) |                                                              | Note: links 2/3 are OC                                       |
| Gigabyte B360 M AORUS PRO ATX   | [Link](https://github.com/wangwanjie/Gigabyte-B360-EFI)      |                                                              |                                                              |
| Gigabyte B360 AORUS Gaming 3    | [Link](https://github.com/littlegtplr/Hackintosh-Clover-folder-for-Coffee-Lake-builds) |                                                              |                                                              |
| Gigabyte B360M D2V | [Link](https://github.com/Matchas-xiaobin/EFI-B360m_d2v_OpenCore_dvi_uhd630) | | Gigabyte B360M, DVI output supported |
| Gigabyte B360M D3H              | [Link](https://github.com/laelsirus/GA-B360M-D3H-with-UHD630-iGPU-AMD-dGPU-CLOVER) |                                                              | GA-B360M-D3H                                                 |
| Gigabyte B360M DS3H             | [Link](https://github.com/sqlsec/B360M-DS3H-I5-9600KF-RX580-CLOVER) |                                                              | guangguang's own build: i5-9600KF RX580                                    |
| Gigabyte B365M Aorus Elite      | [Link](https://github.com/ChuanfengZhang/Gigabyte-B365M-UHD630-Clover) [Link](https://github.com/hookybaby/hackintoshEFI) | [Link](https://www.bugprogrammer.me/2020/05/27/Hackintosh_for_Z490_10900K.html) | Gigabyte B365M i5-9400 UHD630 Clover config<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Gigabyte B460M Aorus Pro        | [Link](https://github.com/dovtuan/Gigabyte-B460M-Aorus-Pro-Hackintosh-Open-Core) [Link](https://github.com/duongnguyensr/opencore-efi)<br />[Link](https://github.com/nhd2106/EFI-Hackintosh-B460M-Aorus-Pro-Core-i5-10400-RX-580-wifi-intel-AX200) |                                                              | i5-10400 / RX570<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B460M-DS3H             | [Link](https://github.com/bangbaew/Gigabyte-B460M-DS3H-Hackintosh) |                                                              | i5-10400 / RX480<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B560M AORUS PRO        | [Link](https://github.com/Vepoe/Gigabyte_B560m_Aorus_Pro-10400-5500xt-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B560M AORUS Pro AX |                                                              | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte B860M AORUS ELITE WIFI6E ICE | [Link](https://github.com/kreactnative/hackintosh-tahoe-285K-B860M) | |  |
| Gigabyte C246 WU4               | [Link](https://github.com/SeonMe/Gigabyte-C246-WU4-Hackintosh-OC) |                                                              | Intel Xeon E-2278G / Sapphire RX 5500XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Designaire Z390        | [Link](https://github.com/baughmann/designaire-z390-intel-i9-9900k-opencore) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| G1 sniper M7 intel B150M        | [Link](https://github.com/infonekingdom/G1M7)                |                                                              |                                                              |
| Gigabyte H81M-D2 | [Link](https://github.com/cmd2001/GA-H81M-D2-i5_4590-GT730-Opencore-BigSur) | | |
| Gigabyte H110M-H                | [Link](https://github.com/suggested-username/EFI-GIGABYTE-H110M-H-BIGSUR-OPENCORE) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte mdh11ki                | [Link](https://github.com/wtsjw/Gigabyte-mdh11ki-hackinosh-EFI) |                                                              | Also works with  Gigabyte mdh11hi                                    |
| Gigabyte H110m sh2              | [Link](https://github.com/DMNerd/Hackintosh_EFI)             |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H110M S2HP             | [Link](https://github.com/teodorcucu/Hackintosh-Skilake-GA-H110M-S2HP-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H170 HD3               | [Link](https://github.com/yrambler2001/Hackintosh-Intel-Core-i5-6500-Gigabyte-GA-H170-HD3-iGPU-OpenCore) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H310M A 2.0 R1 | [Link](https://github.com/dclive/H310MA20r1) | |  |
| Gigabyte H310M DS2 2.0 | [Link](https://github.com/hid0/efi-oc-hackintosh-coffeelake-i3-9100f) | | |
| Gigabyte H370m D3h              | [Link](https://github.com/ahmedrafayat/OC-EFI-i7-8700)       |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H370 HD3               | [Link](https://github.com/ktg5/H370-HD3-Hackintosh-OC)       |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H410MH                 | [Link](https://github.com/aspisklov/EFI_i3-10100-Gigabyte-H410M-H) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte H410M S2H              | [Link](https://github.com/Pass-Ingby/Hackintosh-EFI-Gigabyte-H410M-S2H-i5-10400-iGPU-UHD630-OpenCore-v067) |                                                              |                                                              |
| Gigabyte H470I AORUS PRO AX     | [Link](https://github.com/ljzxzxl/gigabyte-h470i-hackintosh-efi) |                                                              |                                                              |
| Gigabyte X299 Aorus Ultra Gamin | [Link](https://github.com/Inmike02/X299-EFI)                 |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte X299 Designare EX | [Link](https://github.com/Inmike02/X299-EFI) | |  |
| Gigabyte X370N                  | [Link](https://github.com/qinkangdeid/z370n-wifi-hackintosh) |                                                              | Gigabyte Z370N                                               |
| Gigabyte H87M-D3H               | [Link](https://github.com/aqeebimtiaz/EFI-for-Mojave-Hackintosh-Gigabyte-H87M-D3H-i34440-HD4600-8GB) |                                                              |                                                              |
| Gigabyte GA-Z170XP-SLI          | [Link](https://github.com/novseje/ga-z170xp-sli-hackintosh-clover) |                                                              |                                                              |
| Gigabyte Z270X-UD3              | [Link](https://github.com/cfryerdev/efi-opencore-7700K-Z270X-UD3) |                                                              | OpenCore 0.6.0<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z270X-UG               | [Link](https://github.com/icedterminal/ga-z270x-ug)          | [Link](https://github.com/icedterminal/ga-z270x-ug/blob/master/README.md) | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z370N WIFI             | [Link](https://github.com/b166ar/Mac-Mini-Killer) [Link](https://github.com/yangbe/z370n-wifi-vega64) [Link](https://github.com/zhangdongpo/Z370N-Wi-Fi-Hackintosh-EFI)<br />[Link](https://github.com/edenpulse/z370n-i7-8700K-RX5700XT-Odin) [Link](https://github.com/bdragonh/T480S-BIGSUR-EFI) [Link](https://github.com/jimpalompa/OpenCore-Gigabyte-Z370n-Wifi) |                                                              | Mac-Mini-Killer<br />Z370N WIFI VEGA64<br />jimpalompa: i7-8700K + RX 6600 / Sequoia native without OCLP / BIOS F14 requires CFG unlock |
| Gigabyte Z370 HD3               | [Link](https://github.com/Hasodikis/GA-Z370-HD3-Hackitosh-BIG-SUR) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z370 HD3P              | [Link](https://github.com/kinoute/Hack-Z370-HD3P-i5-8400)    |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS             | [Link](https://github.com/cmer/gigabyte-z390-aorus-master-hackintosh) |                                                              | **Note:**<br />If the CPU is not 9900k/9700k/8500/8700k,<br />the `Device RTC` patch is required<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS ELITE       | [Link](https://github.com/liusming/hackintosh)               |                                                              | I9-9900K/Intel (Z380) HD 630 2G<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Aorus Pro         | [Link](https://github.com/sarkrui/Hackintosh-Z390-Aorus-Pro-9700K-RX580) |                                                              | OpenCore/i7-9700K/Sapphire RX580 8G<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS PRO WIFI | [Link](https://github.com/artsbyankit/z390-rtx3060-sequoia-hackintosh) | | i7-9700K + RTX 3060 (NullMoth) / Sequoia |
| i7-12700F + RX 6800 XT | [Link](https://github.com/Unreal-3D/hackintosh-i7-12700f-rx6800xt) | | iMacPro1,1 |
| Gigabyte Z390 AORUS PRO         | [Link](https://pcpartpicker.com/product/L9YLrH/gigabyte-z390-i-aorus-pro-wifi-mini-itx-lga1151-motherboard-z390-i-aorus-pro-wifi) |                                                              | WIFI Mini ITX<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS PRO WIFI    | [Link](https://github.com/shiruken/hackintosh) [Link](https://github.com/FlopRe/hackintosh-Z390-gigabyte-aorus-pro-wifi-OpenCore-9600K-iGPU) |                                                              | i7-9700K + Radeon RX 5700 XT                                 |
| Gigabyte Z390 Master            | [Link](https://github.com/felixyin/clover-z390master-i99900k-rx580-970pro) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 AORUS MASTER ATX  | [Link](https://github.com/vmzhivetyev/hackintosh-efi)        |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 DESIGNARE         | [Link](https://github.com/joostiphone/Z390-Hackintosh-Joost) [Link](https://github.com/Mac944/Opencore-i9-9900K-Z390-Designare-RX-6800XT) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 I Aorus Pro WiFi  | [Link](https://github.com/vfalanis/opencore-aorus-z390i-pro-wifi) [Link](https://github.com/WJingC/Gigabyte-Z390-I-Hackintosh-OpenCore) |                                                              |                                                              |
| Gigabyte Z390 M Gaming          | [Link](https://github.com/tspng/gigabyte-z390-m-gaming-hackintosh) |                                                              | Gigabyte Z390m<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 gaming            |                                                              | Xiaohui's own build: i5-9600K RX580 2304SP mining card                           | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Gaming X          | [Link](https://github.com/wqh0109663/Gigabyte-Z390-Gaming-X-Hackintosh) [Link](https://github.com/L0ngxhn/hackintosh-GIGABYTE-Z390-GAMING-X) [Link](https://github.com/raycool/Gigabyte-Z390-Gaming-X-Hackintosh-I7-9700K-SAPPHIRE-5500XT) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 M                 | [Link](https://github.com/xxiaofeng132/Gigabyte-Z390M-Gaming-Hackintosh) |                                                              | Gigabyte Z390m-gaming<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390 Ultra             | [Link](https://github.com/mrpaulphan/gigabyte-z390-ultra-master-hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z390-UD                | [Link](https://github.com/kong-git/Z390-OC-UHD630) [Link](https://github.com/kong-git/Z390-UD-RX580)<br />[Link](https://github.com/shayinqi/Hackintosh-opencore-giga-z390ud-efi-5700xt) |                                                              | OpenCore iGPU / RX580 dGPU<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS ELITE       | [Link](https://github.com/bugprogrammer/hackintosh/tree/Z490-AORUS-ELETE+10900K+RX5700XT) [Link](https://github.com/tuanht/hackintosh-10600k-z490-aorus-elite-5700xt) |                                                              | OC: 10900K+5700XT<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS Pro AX      | [Link](https://github.com/ankanpratik/Gigabyte-Z490-AORUS-Pro-AX-EFI-OpenCore-) [Link](https://github.com/zxyboy/i9-10850K-Z490-AORUS-PRO-AX) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 AORUS Master      | [Link](https://github.com/hoangviet/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Aorus-Master) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Aorus Ultra       | [Link](https://github.com/tagyro/Hackintosh_Gigabyte_Z490_Aorus_Ultra) [Link](https://github.com/rayovims/Hackintosh-EFI-Partion) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 UD                | [Link](https://github.com/adrianlungu/OpenCore-Z490-UD-rev-10) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Vision D          | [Link](https://github.com/SchmockLord/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Vision-D) [Link](https://github.com/xiaovie/Hackintosh-Intel-i9-10900k-Gigabyte-Z490-Vision-D)<br />[Link](https://github.com/rursache/Hackintosh-i9-10900k-Z490-Vision-G) [Link](https://github.com/eos-alchemist/EFI.Z490.Vision.D) |                                                              | OC: 10900K+Radeon VII<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Vision G          | [Link](https://github.com/georgetree/hackintosh-10700k-Gigabyte-Z490-Vision-g) [Link](https://github.com/samuel21119/Intel-i9-10900-Gigabyte-Z490-Vision-G-Hackintosh)<br />[Link](https://github.com/5T33Z0/Gigabyte-Z490-Vision-G-Hackintosh-OpenCore) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490 Gaming X          | [Link](https://github.com/weiyien/Hackintosh_GIGABYTE_Z-490_I5-10400) [Link](https://github.com/SwimmingPig/Hackintosh-Intel-i5-10400-Gigabyte-Z490M-Gaming-X) |                                                              | OC: 10400 + RX5500XT (iGPU not driven, handled separately)<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490M Gigabyte Z490 | [Link](https://github.com/Matt-dere/Hackintosh-Intel-i9-10850k-Gigabyte-Z490-AirDrop-AMD-580-IGPU) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z490I AORUS ULTRA      | [Link](https://github.com/abing258/z490i-i9-10850k-5500xt)   |                                                              | i9-10850k RX5500XT                                           |
| Gigabyte Z590 Aorus  Master | [Link](https://github.com/Cam396/Aorus-Z590-Master-EFI) | |  |
| Gigabyte Z590 Vision D | [Link](https://github.com/luchina-gabriel/GIGABYTE-Z590-VISION-D-10900K-RX-6900XT) | | |
| Gigabyte Z590 Vision G | [Link](https://github.com/chuihairu/GIGABYTE-Z590-G-i510500-RX5600XT-Hackintosh)| | i510500K + RX5600XT + Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)  |
| Gigabyte Z590M Gaming X | [Link](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z590M-GAMING-X-11900K-ES-QV1K-RX6900XT) | | |
| Gigabyte Z690 Aorus Elite AX | [Link](https://github.com/luchina-gabriel/EFI-GA-Z690-AORUS-ELITE-AX-12900K-RX6900XT) [Link](https://github.com/rursache/Hackintosh-13900k-Z690-AORUS-ELITE-AX-DDR5-AMD-6900XT) | | Link 2 is Intel 13900k |
| Gigabyte Z690 Aorus Pro | [Link](https://github.com/kreactnative/Z690-12900K-RX6600XT-DDR5-Monterey) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z690I Aorus | [Link](https://github.com/glekner/Z690I-AORUS-OC-EFI) | | |
| Gigabyte Z690 Gaming X          | [Link](https://github.com/bestplay9384/EFI-GIGABYTE-Z690-Gaming-X-DDR4-12700K-RX5700XT-Hackintosh) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| Gigabyte Z790 Aorus Elite | [Link](https://github.com/Xmingbai/Gigabyte-Z790-Aorus-Elite-13900KF-hackintosh) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Gigabyte Z790 Aorus Elite AX | [Link](https://github.com/domiey/Gigabyte-Z790-Aorus-EliteAX-i9-14900K-RX6800XT-OpenCore-Hackintosh) | | i9-14900K + RX 6800 XT / Tahoe 26.7.3 |
| Gigabyte Z790 Aorus Master | [Link](https://github.com/casstsai/13900k-z790-aorus-master) | | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Z890M AORUS ELITE WIFI7 ICE | [Link](https://github.com/7HE-W0R1D/Hackintosh-Z890M) [Link](https://github.com/kreactnative/hackintosh-tahoe-z890m-270k-plus) | |  |
| Gigabyte Z77P D3                | [Link](https://github.com/cloverkits/GA-Z77P-D3-EFI)         |                                                              | GA-Z77P-D3                                                   |
| Gigabyte Z77X D3H               | [Link](https://github.com/nickw444/opencore-efi)             |                                                              |                                                              |
| Gigabyte GA-Z77X-DS3            | [Link](https://github.com/tdyn2000/GIGA-Z77X-DS3-Catalina-EFI) |                                                              |                                                              |
| Gigabyte Z97n WiFi              | [Link](https://github.com/POP3UR/EFI-Opencore-z97n-Big-Sur)  |                                                              |                                                              |
| Gigabyte Z97 D3H                | [Link](https://github.com/betteray/OpenCore-EFI-Actions) |                                                              | GIGABYTE Z97n WiFi                                           |
| Gigabyte Z97X Gaming 5          | [Link](https://github.com/amogh-w/Hackintosh-4790K-Z97X-GTX-960) [Link](https://github.com/maximum-maxness/Z97MX-Gaming-5-4790K-Hackintosh) |                                                              |                                                              |
| Gigabyte collection                   | [Link](https://github.com/Baio1977/EFI-Varie-Hackintosh/tree/main/EFI%20Desktop/GIGABYTE) |                                                              |                                                              |
| Gigabyte GA-B250M-DS3H | [Link](https://github.com/lshbluesky/OC-GA-B250M-DS3H-Hackintosh) | | OC 1.0.8 / macOS 15.8.5 Sequoia |
| Gigabyte Z87P-D3 | [Link](https://github.com/orion-a13/hackintosh-z87p-d3-rx580) | | Xeon E3-1231 v3 / RX 580 / MacPro7,1 / Sonoma 14 stable → Tahoe 26 upgrade notes / OC 1.0.8 |

### HP

| **Desktop (partial)**             | Repository                                                     | Guide | Notes              |
| ---------------------------- | ------------------------------------------------------------ | -------- | ----------------- |
| HP 288 Pro G5 | [Link](https://github.com/liuqqqhuan/HP-288PRO-G5-EFI) |  |  |
| HP Compaq Pro 4300           | [Link](https://github.com/ichelash/HP4300EFI)                |          |                   |
| HP EliteDesk 400 G1 DM       |                                                              |          |                   |
| HP Pro c640 (Dratini) | [Link](https://github.com/yangjinhao2024/hp-pro-c640-hackintosh) | | i5-10310U / UHD 620 / Sonoma 14.8.3 / Chromebook conversion |
| HP EliteDesk 800 G1 DM/USDT  |                                                              |          |                   |
| HP EliteDesk 800 G2          | [Link](https://github.com/taitran91095/HP800-G2-Mini-OpenCore) [Link](https://github.com/impulse/OpenCore-EliteDesk-800-G2SFF) |          |                   |
| HP EliteDesk 800 G2 DM       | [Link](https://github.com/randyzhong/HP-EliteDesk-800-G2-DM-Hackintosh) |          |                   |
| HP EliteDesk 800 G2 Tower PC | [Link](https://github.com/sakoula/HP-EliteDesk-800-G2-6700)  |          | i7-6700 (Skylake) |
| HP EliteDesk 800 G3          | [Link](https://github.com/lavjamanxd/hp-elitedesk-g3-hackintosh) |          |                   |
| HP EliteDesk 800 G3 DM       | [Link](https://github.com/randyzhong/OS-X-HP-EliteDesk-800-G3-DM-Clover) |          |                   |
| HP EliteDesk 800 G3 Mini     | [Link](https://github.com/francoisminh/Hackintosh-EliteDesk-800-G3-Mini-65W) [Link](https://github.com/MkaliezZ/HP-EliteDesk-800-G3-Mini-Hackintosh-EFI-Sequoia) |          |                   |
| HP EliteDesk 800 G4 DM       | [Link](https://github.com/jerry31279/HP-EliteDesk-800-G4-DM-35W-RX560) [Link](https://github.com/cmalf/HP-EliteDesk-800-G4-G5-Hackintosh) [Link](https://github.com/lizanyang3/hp-800-g4-dm-opencore) |          | CFL/CFLR class (i7-8700), universal EFI for G4/G5 DM 35W/65W (Sonoma to Sequoia 15.5) |
| HP EliteDesk 800 G4 Mini     | [Link](https://github.com/itskaizad/Elitedesk-800-G4-Hackintosh) [Link](https://github.com/Shadowghost/elitedesk-800-g4-mini-macos-efi) |          |                   |
| HP EliteDesk 800 G5 Mini     | [Link](https://github.com/Haveacry/OpenCore_HP-EliteDesk-800-G5-DM) [Link](https://github.com/m-zaw/HP-EliteDesk-800-G5-Mini-Hackintosh) |          |                   |
| HP Elite Slice               | [Link](https://github.com/demon3434/Hackintosh-EFI-HP_Elite_Slice)                                                                         |      | Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com)    |
| HP Hamar-powered PC | [Link](https://github.com/QuanTrieuPCYT/HPHamar_Hackintosh) | | |
| HP Omen 30L                                     | [Link](https://github.com/ethlocker/hp_omen_30L_big_sur_hackintosh) |                                                              | CPU: Core i9-10000k Comet lake<br />AMD Radeon RX 580        |
| Hp Prodesk 400G2 DM          | [Link](https://github.com/july929/Hackintosh-Hp-Prodesk-400G2-DM-EFI) |          |                   |
| HP Prodesk 400 G4 MT         |                                                              |          |                   |
| HP Prodesk 400 G6            | [Link](https://github.com/duccnv-1684/OC_HP_Prodesk_400_G6)  |          |                   |
| HP ProDesk 480 G4            | [Link](https://github.com/SummerEmber/HP-ProDesk-480-G4)     |          |                   |
| HP 255 G7 | [Link](https://github.com/Bebrokbelok/OpenCore-Hackintosh-HP-255-G7) | | Ryzen 5 3500U |
| HP Prodesk 600 G1 DM         | [Link](https://github.com/ZqinKing/EFI-HP-ProDesk-600-G1-DM) [Link](https://github.com/Mr-Zhang-1/600G1-DM-BigSur-OC) |          |                   |
| HP Prodesk 600 G1 SFF        | [Link](https://github.com/kidddjh/HP-Prodesk-600-G1-SFF)     |          |                   |
| HP ProDesk 600 G2 DM         | [Link](https://github.com/wcjxixi/HP-ProDesk-600G2-DM-Hackintosh) [Link](https://github.com/ningye2012/HP-600G2-DM-Hackintosh) |          |                   |
| HP Prodesk 600 G3 | [Link](https://github.com/omriberchman/HP-prodesk-600-G3-Hackintosh-EFI-OpenCore-) | | |
| HP ProDesk 600 G4            |                                                              |          |                   |
| HP Z420                      | [Link](https://github.com/yansheng1003/Hackintosh) [Link](https://github.com/joepool/Hackintosh-HP-Z420-OpenCore) |          | E5 1650v2         |
| HP ProDesk 680 G3 Mt         | [Link](https://github.com/ivan19871002/HP-ProDeks-680-G3-MT-Hackintosh)	|		|		|
| HP Z600 Workstation          |                                                              |          | Mac-Mini-Killer   |
| HP Z620 Workstation          | [Link](https://github.com/d4vinder/HP-Z620-Hackintosh-macOS-Catalina) [Link](https://github.com/mokiii/HP-Z620-Hackintosh-macOS_10.13-10.15) |          |                   |
| HP ZBook G1	|[Link](https://github.com/bangmaple/HP-ZBook-G1-OpenCore)	|		|		|
| HP EliteBook 850G3	|[Link](https://github.com/lucasrequile/OCEliteBook850G3)	|		|		|
| HP Z230 SFF Workstation	|[Link](https://github.com/keczejo/HP-Z230-Hackintosh)	|		|		|
| HP ZHAN 99 Pro G1 MT         | [Link](https://github.com/Z-fly/HP-ZHAN-99-Pro-G1-MT-Hackintosh) |          | UHD630            |
| HP Z2 G5 SFF | [Link](https://github.com/zjpyb/HP-Z2-G5-SFF-Hackintosh) | | QTB3 ES 10C/20T / UHD 630 no output / Radeon Pro WX 4100 / ALC222 alcid=12 / BCM94360Z4 / Sonoma 14.8.9 / OC 1.0.8 / iMac20,2 |

### Intel

| **Desktop (partial)**          | Repository                                                                                                                                                                         | Guide                                                                                                                          | Notes                                            |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| Intel NUC 5, 6, 7, 8 series | [Link](https://github.com/RehabMan/Intel-NUC-DSDT-Patch)                                                                                                                         | [Link](https://www.tonymacx86.com/threads/guide-intel-kaby-lake-nuc7-using-clover-uefi-nuc7i7bnh-nuc7i5bnk-nuc7i3bnh-etc.261711/) | mini PC                                       |
| **NUC9QNX** | [Link](https://github.com/daliansky/Intel-NUC9-Hackintosh) | [Link](https://item.taobao.com/item.htm?id=732931461537) [Link](https://blog.daliansky.net/Intel-NUC9-Hackintosh-and-macOS-Sonoma-Installation-Tutorial.html) | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| NUC5I5RYH                 | [Link](https://github.com/rangerwill/nuc5i5ryh-hackintosh-efi-catalina-10.15.7)                                                                                                  |                                                                                                                                   |                                                 |
| NUC6I5SYH                 | [Link](https://github.com/AnhTu6610/EFI-intel-nuc6i5syh)                                                                                                                         |                                                                                                                                   |                                                 |
| NUC8-BEH/BEK            | [Link](https://github.com/Lorys89/Intel-NUC8-Hackintosh) [Link](https://github.com/HaloRage/nuc8-hackintosh-efi) [Link](https://github.com/ZGCONG/NUC8ixBEx-Hackintosh-macOS26)                                                                                                                                                         |                                                                                                                                 | Link 3 is NUC8i3/i5/i7BEK/BEH + BCM94360CS2 / Tahoe / OC 1.0.8 |
| NUC8I5BEH                 | [Link](https://github.com/dongyubin/nuc8i5beh) [Link](https://github.com/csrutil/NUC8I5BEH)                                                                                      | [Link](https://chengxuxiaohei.cn/mac-anzhuang.html) [Link](https://osy.gitbook.io/hac-mini-guide/)                                |                                                 |
| NUC8i5BEK                 | [Link](https://github.com/Hyejeongdd/NUC8i5BEK-Hackintosh) [Link](https://github.com/Radahn93/NUC8i5BEK-Hackintosh) |                                                                                                                                   |                                                 |
| NUC8i7BEH                 | [Link](https://github.com/sarkrui/NUC8i7BEH-Hackintosh-Build) [Link](https://github.com/wilsonnkwan/Hackintosh-NUC8i7BEH-Catalina) [Link](https://github.com/honglov3/NUC8I7BEH) | [Link](https://osy.gitbook.io/hac-mini-guide/)                                                                                    | Link 3 is `OC`                                   |
| NUC9I7QNX            | [Link](https://github.com/bemble/Hackintosh-NUC9I7QNX-OpenCore)                                                                                                                                                         |                                                                                                                                 |                                        |
| NUC9i9QNX Ghost Canyon | [Link](https://github.com/ayushere/NUC9-Hackintosh-Tahoe) | | Tahoe 26.7.3 / OC 1.0.9 / MacPro7,1 / ForbiddenItlwm |
| NUC7i7BNH                 | [Link](https://github.com/calebchow9/Intel-NUC7i7BNH-Hackintosh)                                                                                                                 |                                                                                                                                   |                                                 |
| NUC7i5BEK                 | [Link](https://github.com/331296441/NUC7i5BEK)                                                                                                                                   |                                                                                                                                   |                                                 |
| NUC10i7/i5/i3             | [Link](https://github.com/mbarbierato/Intel-NUC10i3FNK) [Link](https://github.com/HawkysCC/Hackintosh-NUC10i7) [Link](https://github.com/nuc-hackintosh/nuc10-efi)<br />[Link](https://github.com/hackintosh-efi/intel-nuc10)            |                                                                                                                                   | Supports Big Sur<br />Link 2 supports the latest AirportItlwm |
| H610 | [Link](https://github.com/cuihairu/H610-i5-12400F-RX5600XT-Hackintosh) | | i5-12400F + RX5600XT + Intel AX210 |
| Intel NUC13VYKi5 | [Link](https://github.com/bfykk/NUC13) | | i5-1340P / macOS Tahoe / OC 1.0.8 / SMBIOS iMac20,2 |
| NUC8i7HVK (Hades Canyon) | [Link](https://github.com/Baio1977/Intel-NUC8i7HN) | | i7-8809G / HD 630 + RX Vega M GH 4GB / Intel 8265 / ALC700 / 2×Thunderbolt / Tahoe & Sequoia / Tahoe requires MyKextInstaller for audio |
| NUC11PAHi7 | [Link](https://github.com/XM-LEES/Intel-NUC11PAHi7-Hackintosh) | | i7-1165G7 / Iris Xe 96EU / WhateverXe HW decode / Tahoe 26.7.1 / OC 1.0.9 |
| Nucintosh (general NUC) | [Link](https://github.com/zearp/Nucintosh) | | Intel NUC general EFI collection / OC 1.0.8 |

### Lenovo

| **Desktop (partial)**                           | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Lenovo Qitian M415-D339                 | [Link](https://github.com/static-host/Hackintosh-OpenCore)   |                                                              |                                                              |
| Lenovo Qitian M420-D046 (C)              | [Link](https://github.com/crysehillmes/Hackintosh-Lenovo-M420-D046-C) [Link](https://github.com/july929/Lenovo-QiTian-M420-i3-8100-UHD630-OpenCore-EFI) | [Link](https://github.com/crysehillmes/Hackintosh-Lenovo-M420-D046-C/blob/main/README.cn.md) |                                                              |
| Lenovo TianQi M420                         | [Link](https://github.com/july929/Lenovo-QiTian-M420-i3-8100-UHD630-OpenCore-EFI) |                                                              |                                                              |
| LenovoQitianM425-N050 | [Link](https://github.com/bpefei/Lenovo-QiTian-M425-N050-OpenCore-EFI) | | |
| Lenovo Tianyi 510S                           | [Link](https://github.com/274860460/lenovo-510s-i5-9400_HUD630_Hackintosh_EFI) |                                                              | i5-9400 Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Tianyi 510S Mini                      | [Link](https://github.com/daliansky/Lenovo-TianYi-510S-Mini-Hackintosh) |                                                              | Lenovo Tianyi 510S Mini<br />Used by daliansky, maintained long-term<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Ideacenter A340 | [Link](https://github.com/comp-labs/macOS-Kexts-for-Lenovo-Ideacenter-A340) | |  |
| Lenovo ThinkCentre M4500q                  | [Link](https://github.com/samawong/hackintosh-clover-configure-for-lenovo-m4500q-n000-model) |                                                              |                                                              |
| Lenovo ThinkCentre M710Q                   | [Link](https://github.com/daliansky/Lenovo-M710Q-Hackintosh) |                                                              | Used by daliansky, maintained long-term<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M720Q                   | [Link](https://github.com/fronttang/Lenovo-ThinkCentre-M720Q-Hackintosh) [Link](https://github.com/tobagin/m720q-OpenCore-Catalina/)<br />[Link](https://github.com/revunix/ThinkCentre-M720Q) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre e 73                    | [Link](https://github.com/riku2015/Efi-files-for-lenovo-e73) |                                                              |                                                              |
| Lenovo M73 Tiny                            | [Link](https://github.com/rehandalal/m73-tiny-hackintosh) [Link](https://github.com/yingw/Lenovo-ThinkCentre-M73-Tiny-Hackintosh)<br />[Link](https://github.com/SakuraiLH/Thinkcentre-m73-hackintosh-OPENCORE-EFI) |                                                              |                                                              |
| Lenovo ThinkCentre M93p Tiny               | [Link](https://github.com/mingcheng/lenovo-thinkcentre-m93p-hackintosh) [Link](https://github.com/SummerEmber/Lenovo-ThinkCentre-M93p-Tiny)<br />[Link](https://github.com/julioalvarezrd/ThinkCentre-M93p-Tiny-BigSur) [Link](https://github.com/riverLethe9/Thinkcentre-m93p-Tiny-EFI) |                                                              |                                                              |
| Lenovo Thinkcentre M910x                   | [Link](https://github.com/ylen0l/Hackintosh-Lenovo-Thinkcentre-M910x-OpenCore-Efi) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M920X | [Link](https://github.com/immwind/m920x-efi) [Link](https://github.com/asablue65/Lenovo-M920X-Tiny) | | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo ThinkCentre M900 SFF | [Link](https://github.com/caturskitkat/M900SFF-Hackintosh-OpenCore) | | Kaby Lake iGPU spoofed (iMac18,1) / Tahoe 26.7.3 / OC 1.0.9 / AX210 |
| Lenovo ThinkStation P320 Tiny              | [Link](https://github.com/chencaidy/Hackintosh-OC-Lenovo-P320-Tiny) [Link](https://github.com/jonnnnnny/P320-QQLT-EFI) |                                                              |                                                              |
| Lenovo ThinkStation P340 Tiny | [Link](https://github.com/juebanlin/P340_Tiny_Opencore_EFI) | | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Thinkcentre M920q                   | [Link](https://github.com/yuppiesnotzhuhao/Lenovo_M920Q_Hackintosh_Bigsur_OC) |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo Thinkpad P1 <br />MobileWorkStation | [Link](https://github.com/p455555555/Thinkpad-P1-EFI)        |                                                              | Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Lenovo B360                                | [Link](https://github.com/ThrRip/OpenCore-EFI-Lenovo-B360-i5-8400) |                                                              | RX5500XT<br />                                               |
| Lenovo ThinkCentre E96 | [Link](https://github.com/mcyaas/ThinkCentre-E96-hackintosh) | | i5-8400 / UHD 630 HDMI to DVI / B360 Lenovo 313A / Sequoia 15.8.2 / OC 1.0.8 |
| Lenovo v410z                               | [Link](https://github.com/harriedgemusic/macOS_Catalina_Lenovo_v410z_CLOVER_EFI) |                                                              | |
| Lenovo Thinkpad T450/T450s	|[Link](https://github.com/racka98/Lenovo-Thinkpad-T450-T450s-Hackintosh-Guide-Opencore)	|		|		|



## Minisforum

| **Desktop (partial)** | Repository | Guide | Notes |
| ---------------- | -------- | -------- | ---- |
| minisforum B550 | [Link](https://github.com/daliansky/minisforum-Elitemini-B550-Hackintosh) |  | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| **minisforum HX80G / HX90G** | [Link](https://github.com/daliansky/minisforum-HX90G-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum NAG6              | [Link](https://github.com/daliansky/minisforum-NAG6-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum U820              | [Link](https://github.com/daliansky/minisforum-u820-hackintosh) [Link](https://github.com/quietseek/Minisforum-U820-Hackintosh-EFI) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| minisforum UM480XT           | [Link](https://github.com/daliansky/minisforum-UM480XT-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum UM560XT           | [Link](https://github.com/daliansky/minisforum-UM560XT-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| minisforum UM580D/UM590      | Link                                                         |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |

### MSI

| **Desktop (partial)**                                  | Repository                                                     | Guide                                                     | Notes                                                         |
| ------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| MSI B250M-E                                       | [Link](https://github.com/rakiy/Hackintosh_MSI_B250M_EFI)    |                                                              |                                                              |
| MSI B760M BOMBER DDR4 | [Link](https://github.com/mingyang2009/b760m-13400f-hackintosh-tahoe) | | i5-13400F / RX 6650 XT / Tahoe |
| MSI MPG Z390 Gaming Plus | [Link](https://github.com/skippydream/MSI-Z390-Gaming-Plus-Hackintosh-EFI) [Link](https://github.com/anonymous-writer/MSI-MPG-Z390-GAMING-PLUS-OC) | | i7-9700 / RX 580 / Tahoe 26.7.2 / MacPro7,1 |
| MSI B250 GAMING PRO CARBON                        | [Link](https://github.com/AurelienAudero/i5-7400-EFI-by-Aure) |                                                              |                                                              |
| MSI B250M MORTAR                                  | [Link](https://github.com/SummerEmber/MSI-B250M-MORTAR)      |                                                              |                                                              |
| MSI B360                                          | [Link](https://github.com/SuperNG6/MSI-b360-10.14.4-EFI)     |                                                              | Also works with <br />MAG Z390 TOMAHAWK <br />(MS-7B18)<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI B360M Bazooka                                 | [Link](https://github.com/ririxidev/B360-macOS)              |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M MORTAR                                  | [Link](https://github.com/andot/MSI-B360M-MORTAR-IMACPRO-EFI) [Link](https://github.com/ZzzM/Hackintosh-MSI-B360M-MORTAR) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M i3-8100/rx570                           | [Link](https://github.com/shm007g/hackintosh-msi-b360m-i3-8100-rx570) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B360M MORTAR                                  | [Link](https://github.com/GeQ1an/MSI-B360M-MORTAR-HACKINTOSH-OPENCORE-EFI) [Link](https://github.com/CeuiLiSA/Opencore-EFI) | [Link](https://github.com/GeQ1an/MSI-B360M-MORTAR-HACKINTOSH-OPENCORE-EFI/blob/master/README.md) | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI B365M Pro-VDH                                 | [Link](https://github.com/suggested-username/MSI-B365M-PRO-VDH-OPENCORE-HACKINTOSH) |                                                              |                                                              |
| MSI B460I GAMING EDGE WIFI                        | [Link](https://github.com/zhaxingyu/MSI-B460i-Hackintosh)    |                                                              |                                                              |
| MSI B460M MORTAR                                  | [Link](https://github.com/fpfeng/Hackintosh-10400-B460M-MORTAR) <br/>[Link](https://github.com/josways/B460M-MORTAR) <br />[Link](https://github.com/cheneyxx/Hackintosh-10400-B460M-MORTAR) |                                                              | I5-10400 / RX560 <br/> I5-10400 / RX550<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI MAG B560M MORTAR WIF                          | [Link](https://github.com/sqlsec/MSI-MAG-B560M-MORTAR-i7-10700) [Link](https://github.com/zipplike/MSI-B560M-MORTAR-i5-10400-RTX5050-Hackintosh-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI MAG B660M MORTAR                              | [Link](https://github.com/yzchan/MSI-MAG-B660M-MORTAR-DDR4-12600K-EFI) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MAG B660M MORTAR WIFI DDR4                        | [Link](https://github.com/abc408880155/12490F-MSI-B660M-D4-WIFI-MORTAR-RX6600-EFI) [Link](https://github.com/zemise/12490F-MSI-B660-MORTAR-WiFi-RX6600-EFI-OC) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)<br />zemise build: Tahoe 26.7.3 (25G342) / 12490F + RX 6600 / AX211 + BCM94360CD |
| MSI PRO B660M-A WIFI                              | [Link](https://github.com/laggykiller/Hackintosh_MSI_B660M-A_WIFI_DDR4) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI H270 GAMING M3                                | [Link](https://github.com/basett1/OPENCORE-EFI-MSI-H270-GC-TITAN-RIDGE) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI H410M-A PRO                                   | [Link](https://github.com/goomadao/MSI-H410M-A-PRO-OpenCore-EFI) [Link](https://github.com/jkimieck/MSI440_CATALINA) |                                                              |                                                              |
| MSI H410M-PRO-VH                                  | [Link](https://github.com/Abhinavcs7/EFI-For-MSI-H41OM-PRO---VH-MacOS-big-sur-) |                                                              | i3-10100                                                     |
| MSI H410M BOMBER                                  | [Link](https://github.com/dakezi/i3-10100-MSI-H410M-BOOMER-UHD630-Hackintosh-EFI) |                                                              | i3-10100                                                     |
| MSI H61-P31/W8                                    | [Link](https://github.com/rahmanhadi/EFI-CLOVER_MSI-H61)     |                                                              |                                                              |
| MSI H81M-IE35                                     | [Link](https://github.com/MoeGuoH/EFI-MSI-H81M-IE35)         |                                                              |                                                              |
| MSI H270 GAMING M3 + Thunderbolt 3 GC Titan Ridge | [Link](https://github.com/basett1/OPENCORE-EFI-MSI-H270-GC-TITAN-RIDGE) |                                                              |                                                              |
| MSI X99A Sli Plus                                 | [Link](https://github.com/gemini64/opencore-msi-x99a)        |                                                              |                                                              |
| MSI Z270 PC-MATE                                  |                                                              |                                                              |                                                              |
| MSI Z370-A                                        | [Link](https://github.com/daliansky/Z370-Hackintosh)<br />[Link](https://github.com/FrostMiKu/msi-z370-hackintosh) | [Link](https://github.com/daliansky/Z370-Hackintosh)         | Used by daliansky, maintained long-term<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z370 OC Gaming                                | [Link](https://github.com/FrostMiKu/msi-z370-hackintosh)     |                                                              | LTS                                                          |
| MSI Z370m mortar                                  | [Link](https://github.com/JackyCZJ/Z370M-MORTAR-I7-9700K-M9PEG-CLOVER) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI Z370-TOMAHAWK                                 | [Link](https://github.com/luffythink/Hackintosh-EFI)         | [Link](https://github.com/luffythink/Hackintosh-EFI/blob/master/README.md) | Clover stable and OC versions<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z390-A PRO                                    | [Link](https://github.com/filipac/Working-EFI-OpenCore-0.6.5-MSI-Z390PRO) |                                                              |                                                              |
| MSI Z390-Gaming-EDGE-AC                           | [Link](https://github.com/fnoopv/MSI-Z390-Gaming-Edge-AC_OC) |                                                              | MSI MPG-Z390-Gaming-Edge-ac OpenCore EFI<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z390i Gaming EDGE AC                          | [Link](https://github.com/mojo2012/hackintosh-efi)           |                                                              |                                                              |
| MSI Z390i                                         | [Link](https://github.com/GaryOAO/MSI-Z390i-hackintosh-clover) |                                                              |                                                              |
| MSI Z390 gaming pro carbon                        | [Link](https://github.com/cangzhang/efi-for-9700k-msi-z390-gaming-pro-carbon) [Link](https://github.com/XXCoreRangerX/Hackintosh-Z390-9700K) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI MAG Z390 TOMAHAWK                             | [Link](https://github.com/xushuduo/MSI_Z390_TOMAHAWK_I5-9600K_HACKINTOSH_OPENCORE_EFI) [Link](https://github.com/eamonzzz/EFI-Z390-TOMAHAWK-RX590) |                                                              | MSI MAG Z390 TOMAHAWK + i5-9600K + RX590 HACKINTOSH OPENCORE EFI<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI MEG Z490 ACE                                  | [Link](https://github.com/kreactnative/z490-ace-10700k-catalina) [Link](https://github.com/kreactnative/EFI-z490-ace-10700k-bigSur) |                                                              | Link 1 is catalina, Link 2 = Big Sur<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI MAG Z490 TOMAHAWK                             | [Link](https://github.com/Dir3Rav3n/MSI-MAG-Z490-TOMAHAWK-i7-10700-OpenCore-) [Link](https://github.com/Baio1977/MSI-MAG-Z490-Tomahawk-UHD630) |                                                              | i7-10700 / RX580<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490-A PRO                                    | [Link](https://github.com/evling2020/OpenCore) [Link](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75) | [Link](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75/blob/main/README.md) | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)<br />GPU: Sapphire RX 6600XT<br />Link 2: 5500XT + 10600KF, iGPU untested, Ventura Beta supported |
| MSI Z490M Gaming Edge                             | [Link](https://github.com/redcweed/z490)                     |                                                              | Intel i7-10700 / XFX RX590<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490 Gaming Plus                              | [Link](https://github.com/Flop88/opencore) [Link](https://github.com/ianchb/Hackintosh_EFI_OpenCore_MSI_Z490A_PRO_MS7C75) |                                                              | i5-10400f / RX550<br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z490i Unify                                   | [Link](https://github.com/kingwood77/MSI-Z490i-Unify-Hackintosh) [Link](https://github.com/wjz304/Hackintosh-EFI-MSI-Z490i-Unify)<br />[Link](https://github.com/diskerror/EFI) |                                                              | i5-10400 / RX580                                             |
| MSI Z490 S01                                      | [Link](https://github.com/jdjxk/Hackintosh_OpenCore_Z490_i9_10850K_RX5500XT) |                                                              | Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com)      |
| MSI Z490 GODLIKE                                  | [Link](https://github.com/cuihairu/MEG-Z490-GODLIKE-i910900K-RX6900XT-Hackintosh) |                                                              | i9-10900k + RX6900XT <br />Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI Z590i Unify                                   | [Link](https://github.com/malibio/msi-z590i-unify-opencore)  |                                                              |                                                              |
| MSI PRO H610M-E                                   | [Link](https://github.com/cuihairu/MSI-PRO-H610M-E-i3-12100F-RX580-Hackintosh) |                                                              | Intel i3-12100F RX580  Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| MSI MPG Z690 EDGE TI                              | [Link](https://github.com/igarashikenshin/Hackintosh-MSI-Z690-EDGE-TWD4_i7-12700K_RX6800XT) |                                                              |                                                              |
| MSI Z790i EDGE                                    | [Link](https://github.com/conversun/Hackintosh-MSI-Z790i-EDGE-13900K-6900XT-OpenCore) |                                                              |                                                              |
| MSI MPG Z890I EDGE WIFI                           | [Link](https://github.com/kreactnative/hackintosh-tahoe-265KF-z890i-edge-wifi) |                                                              |                                                              |
| MSI Z890 EDGE TI                                  | [Link](https://github.com/xmpace/MSI-Z890-EDGE-TI-ULTRA-7-265k-HACKINTOSH-OPENCORE-EFI) |                                                              |                                                              |
| MSI Z890-P Wifi 7                                 | [Link](https://github.com/sonojo/Hackintosh-MSI-PRO-Z890-P-WIFI) |                                                              |                                                              |
| MSI Z97 Gaming 5                                  | [Link](https://github.com/plcharriere/Hackintosh/blob/master/Z97G5/) |                                                              | i5-4690K                                                     |
| MSI H81M P33                                      | [Link](https://github.com/inokoe/MSI-H81M-P33-Hackintosh-EFI) |                                                              | E3 1246 V3                                                   |

### Mini series

| **Desktop (partial)**             | Repository                                                     | Guide                                                 | Notes                                                         |
| ---------------------------- | ------------------------------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------ |
| Asus PN62                    | [Link](https://github.com/cuteribs/hackintosh/tree/master/ASUS_PN62) |                                                          |                                                              |
| **Beelink EQR5**             | [Link](https://github.com/daliansky/Beelink-EQR5-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](                |
| Beelink SEi8                 | [Link](https://github.com/daliansky/Beelink-SEI8-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| Beelink SER5                 | [Link](https://github.com/daliansky/Beelink-SER5-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| Intel NUC8 Bean Canyon | [Link](https://github.com/HaloRage/nuc8-hackintosh-efi) | | Iris Plus 655 / HDMI+DP audio |
| Lenovo ThinkCentre M720q Tiny | [Link](https://github.com/BIANZHONGYNAG/ThinkCentre-M720q-Tiny-Hackintosh) | | i9-9900T / UHD 630 / BCM4360 |
| Cloud Hin H170               | [Link](https://github.com/kdwycz/cloud-hin-h170-stx-hackintosh) [Link](https://github.com/matri/hipda-h170-opencore) |                                                          | Yunxuan H170                                                    |
| FEVM FN60G & V2 & WE liquid cooling    | [Link](https://github.com/daliansky/FEVM-FN60G-Hackintosh)   |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Deskmini-310                 | [Link](https://github.com/yuqi/Deskmini-310-Hackintosh)      |                                                          | Deskmini-310                                                 |
| Panasonic CF-SV1 (converted mini PC) | [Link](https://github.com/Audrey-cn/sv1-hackintosh) | | i5-1135G7 / Iris Xe 80EU / WhateverXe 0.8.5 / Tahoe 26.7.3 |
| **GEEKOM miniFun9**          | [Link](https://github.com/daliansky/Geekom-miniFun9-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| **GEEKOM miniFun11**         | [Link](https://github.com/daliansky/Geekom-miniFun11-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| GMKTEC NucBox2               | [Link](https://github.com/laggykiller/hackintosh-gmk-nucbox2) |                                                          | Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com)      |
| Soarsea mini PC              | [Link](https://github.com/EngLearnsh/Soarsea-i9-8950HK-Hackintosh) |                                                          | S200H                                                        |
| **Soarsea S210H**            | [Link](https://github.com/daliansky/SoarSea-S210H-Hackintosh) | [Link](https://item.taobao.com/item.htm?id=693991506304) | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| **Soarsea P310S**            | [Link](https://github.com/daliansky/SoarSea-P310S-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| CM238 i7-8950H UHD630 ALC269 | [Link](https://github.com/kkzzhizhou/S200H_I7-8750H_Hackintosh) |                                                          | S200H_I7-8750H mini PC                                        |
| I7-8850H mini PC            | [Link](https://github.com/n0jack/i78850h-minipc-hackintosh)  |                                                          |                                                              |
| T8 Plus (Intel N100) mini PC | [Link](https://github.com/udonsari0101/t8plus-n100-hackintosh) | | Intel N100 / Sonoma |
| DQ77KB                       | [Link](https://github.com/siwilizhao/DQ77KB-I7-3770S-Hackintosh) |                                                          |                                                              |
| morefine S500                | [Link](https://github.com/daliansky/morefine-S500-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| morefine S500+ (5900HX / 5825U) | [Link](https://github.com/xinzhangsw/MoreFine-S500Plus-5900HX-Hackintosh-OpenCore) [Link](https://github.com/AfterYuWei/Morefine-S500-Hackintosh) | | Ryzen 9 5900HX / Sequoia;Ryzen 7 5825U / Tahoe |
| **morefine M600s**           | [Link](https://github.com/daliansky/morefine-M600s-Hackintosh) | [Link](https://item.taobao.com/item.htm?id=659725057885) | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z3](https://hackintosher.taobao.com) |
| TinyMonster ECO              | [Link](https://github.com/daliansky/TinyMonsterECO-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| TinyMonster PRO              | [Link](https://github.com/daliansky/TinyMonsterPro-Hackintosh) |                                                          | Maintained long-term by daliansky<br />Recommended Wi-Fi card: [BCM94360Z4](https://hackintosher.taobao.com) |
| Chuwi AuBox (8745HS) | [Link](https://github.com/DevMau5x/Chuwi-Aubox-8745HS-Hackintosh-Tahoe) | | Ryzen 7 8745HS / Radeon 780M / nullarc / 4K@60 / Tahoe 26.7.x |
| Beelink SER5 5600H | [Link](https://github.com/stellar-gemini/ser5-5600h-hackintosh-tahoe) [Link](https://github.com/passenger-9dev/beelink-ser5max-680m-hackintosh) | | Ryzen 5 5600H / AX210 fix / Tahoe |
| ASRock DeskMini A300 | [Link](https://github.com/Yasin27878/Hackintosh-Asrock-A300) | | Ryzen 5 PRO 4650G / Vega 7 (NootedRed 0.9.0) / Sequoia 15.8.3 / OC 1.0.9 / MacPro7,1 |
| CWWK P6 (Intel N150) | [Link](https://github.com/wl-danshari/n150-hackintosh) | | Intel N150 Twin Lake / WhateverXe / Tahoe / with measured idle power draw |
| GEEKOM A8 | [Link](https://github.com/nxocin/GEEKOM-A8-Hackintosh-EFI) | | R7 8745HS / 780M / 16GB DDR5 / MT7922 / RTL8125BG / Tahoe 26.7.5 / nullarc + AuBox alpha / Experimental |

### NVIDIA models (desktops)

| Model | Link | GPU | Notes |
| --- | --- | --- | --- |
| B550M + 5600X | [BirdRa1n](https://github.com/BirdRa1n/hackintosh-b550m-5600x-rtx5070) | RTX 5070 | macOS Tahoe, sharp HiDPI |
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
| Generic Ryzen + RTX EFI | [SameerAlSahab](https://github.com/SameerAlSahab/Hackintosh-Nvidia-RTX) | RTX series | AMD Ryzen + RTX combo |
| Dell G15 fan control | [1352714198aaaaa-cmd](https://github.com/1352714198aaaaa-cmd/dell-g15-black-apple-fan-control) | — | AWCC ACPI WMI thermal tool |

### Other desktops

| Model                         | Repository                                                     | Guide                                                     | Notes             |
| -------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ---------------- |
| ACER Veriton D430                | [Link](https://github.com/SummerEmber/ACER-Veriton-D430)     |                                                              |                  |
| Acer Aspire TC-780 | [Link](https://github.com/Lost-Entrepreneur439/aspire-tc-780-hackintosh) | | Ventura / OC |
| Sony PS5 (Zen 2 SoC) | [Link](https://github.com/Forte500/PS5-Hackintosh) | | OpenCore + native kexts (Metal/Wi-Fi/BT/Ethernet) |
| HP Pavilion 24-r031a AIO | [Link](https://github.com/StephenFromAccounting/HP-Pavilion-24-r031a-Hackintosh) | | i3-7100T / HD 630 / RTL8822BE / touchscreen TouchRelay / Sequoia 15.7.9 / iMac19,1 |
| Colorful CVN B450M GAMING + 3500X + RTX 2080 Ti | [Link](https://github.com/sjqwert/cvn-b450m-hackintosh) | | NullMoth + SimpleHDA / Tahoe 26.7.2 |
| QNCT desktop | [Link](https://github.com/shubolab/qnct-tahoe-hackintosh) | | macOS 26 Tahoe EFI |
| HP OMEN 40L (Ryzen 7 7700 + RTX 4060 Ti) | [Link](https://github.com/OrcaWaveX/AMD-AM5-RTX40-Hackintosh) | | AMD AM5 + NullMoth RTX 40 series / Tahoe experimental |
| MSI MAG Infinite S3 14th | [Link](https://github.com/at3mic/hackintosh-mag) | | Tahoe / AirDrop through ForbiddenItlwm |
| Gigabyte X570 AORUS ELITE + 5950X + RX 6600 XT | [Link](https://github.com/Mathieumk2/Hackintosh-X570-Aorus-Elite-5950X-RX6600XT) | | Tahoe 26 / OC |
| ASUS PRIME B550M-K + R7 5700X3D + RX 6750 GRE | [Link](https://github.com/wanfy1/b550-tahoe-opencore) | | RX 6750 GRE 10G / Tahoe 26 |
| Lenovo P330 | [Link](https://github.com/diepnt90/hackintosh_p330) | | i7-8700 / requires SecureBootModel=Disabled / Big Sur |
| MSI B760 / i5-12400F + RX 6600 XT | [Link](https://github.com/soul-cat/InterBlackMac) | | i5-12400F / MSI B760 DDR4 / RX 6600 XT 8GB / RTL8125 / Broadcom Wi-Fi / ALC897 / SimpleBCM + SimpleHDA / Sequoia 15 + Tahoe 26 dual EFI / MacPro7,1 |
| Lenovo S510 | [Link](https://github.com/fredricprem/Lenovo-S510-Hackintosh) | | i5-6400 / HD 530 / Monterey |
| Asus X99-Deluxe | [Link](https://github.com/Unleqxt/Asus-X99-Deluxe-EFI-OpenCore-Hackintosh) | | OpenCore EFI |
| MSI H110M PRO-VD + i5-7400 | [Link](https://github.com/Schoji/MSI-H110M-PRO-VD-i5-7400-Hackintosh-OpenCore-EFI) | | HD 630 / Sequoia / sleep and wake |
| i5-9400F + Gigabyte B365 HD3 + GTX 1660 Ti | [Link](https://github.com/wangmingfa/hackintosh-1401) | | MacPro7,1 spoofed / NullMoth + AX210 / 15.8.3 / maintenance handbook for multiple rigs |
| Alienware x14 R1 | [Link](https://github.com/hjn0618/hackintosh-alienware-x14r1) | | Tahoe 26.7.3 |
| GPD P2 Max 2019 | [Link](https://github.com/rowell1/GPD-P2-Max-2019-Hackintosh) | | OC 1.0.8 / Tahoe 26.7.3 / Wi-Fi 5 |
| Huanan Gold B75                     | [Link](https://github.com/ic005k/HUANAN-B75) [Link](https://github.com/LeUKi/Hackintosh-EFI-huanan_B75) |                                                              | e3-1230-v2 RX460 |
| Huanan X79 E5-2670, GTX650       | [Link](https://github.com/cheneyveron/clover-x79-e5-2670-gtx650) | [Link](https://github.com/cheneyveron/clover-x79-e5-2670-gtx650/blob/master/README.md) | Huanan x79 V2      |
| Huananzhi x99 f8                 | [Link](https://github.com/oscaroum/huananzhi_x99_f8)         |                                                              |                  |
| HuananX99TF | [Link](https://github.com/KGDJudy/HUANNA-X99TF-OC-9.1-EFI) | | |
| Huanan B85-ITX Hackintosh                 | [Link](https://github.com/Mustang-Sun/HUANANZHI-B85-ITX-Hackintosh) |                                                              | i5-4690 + 16GB, no dGPU, no Wi-Fi installed, audio works  |
| Ant Country X79 Basic            | [Link](https://github.com/m1qnet/X79-Hackintosh-Catalina)    |                                                              |                  |
| Huanan X79 + E5-2670 v2 (Ivy Bridge-EP) | [Link](https://github.com/Drovosek01/hackintosh-x79-ivy-bridge-opencore) | [Link](https://github.com/Drovosek01/hackintosh-x79-ivy-bridge-opencore/blob/master/english-version.md) | Xeon E5-2670 v2 + RX 580 / Monterey 12.6.1 |
| Supermicro x8dai                 |                                                              |                                                              | Xeon x5680       |
| X79 E5-2696-v2                   | [Link](https://github.com/cmd2001/X79-E5-2696-v2-R9-Nano-Clover-EFI) |                                                              | R9 Nano          |
| X79 X99                          | [Link](https://github.com/nguyenphucdev/OpenCore_X79_X99_Xeon_E5_2650v2) |                                                              |                  |
| X99                              | [Link](https://github.com/Cclown98/X99-OPENCORE-EFI-CATALINA-BIGSUR) [Link](https://github.com/Drovosek01/hackintosh-x99) |                                                              | Xeon E5-2666 v3 (Haswell-EP) / RX580 Nitro+ 4G or RX 6600 / OC + Clover |
| X99 K9 v2 Machinist | [Link](https://github.com/Andrej-Antipov/X99-K9-Machinist-Hackintosh) | | |
| PANSHI X99D4                     | [Link](https://github.com/Andywyh/PANSHI-X99-D4-OC-EFI)      |                                                              |                  |
| Colorful Battle_Axe_C.B250M-HD     | [Link](https://github.com/liuoneping/Battle_Axe_C.B250M-HD-I5-7400-HD630-EFI) |                                                              |                  |
| Colorful Battle Axe C.B360M-HD Magic Sound V20 | [Link](https://github.com/swjtuhyq/colorful-b360m-efi)       |                                                              |                  |
| Colorful CVN B460i                 | [Link](https://github.com/AlphaGHX/Hackintosh-CVN-b460i-efi) [Link](https://github.com/Coceki/CVN-B460i-EFI-Opencore) [Link](https://github.com/Bemly/hackintosh-b460i-mac26) |                                                              | Link 3: i5-10400 + RX 6800 / AX200 / Tahoe 26.6.2 / OC 1.0.7 |
| Colorful C.H110M-K D3 PRO | [Link](https://github.com/wecy-chen/C.H110M-K_D3_PRO) | | |
| Colorful CVN B760I FROZEN | [Link](https://github.com/Heming-Zhong/Colorful_CVN_B760I_FROZEN_WIFI_V20_hackintosh) | | |
| ONDA B460 SD4 | [Link](https://github.com/it1580/Hackintosh-ONDA-B460SD4-EFI) | | |
| ONDA H410 SD4                    | [Link](https://github.com/yinxianwei/ONDA-H410SD4-Hackintosh) |                                                              |                  |
| Onda P75U                        | [Link](https://github.com/hunanhjx/E3-1230v2_GTX760_OpenCore) |                                                              | E3-1230 v2       |
| Asrock Z390M ITX AC	|[Link 1](https://github.com/Good0007/Asrock-Z390M-ITX-AC-Hackintosh-OC)	|		|		|
| Asus ROG STRIX B460-G GAMING	|[Link](https://github.com/JhonsonT/ROG-B460G-10400-UHD630-OPENCORE-BIGSUR)	|		|		|
| Gigabyte B460M Aorus Pro	|[Link](https://github.com/hendraanggrian/OpenCore-Gigabyte-B460M-Aorus-Pro)	|		|		|
| Gigabyte Z390 Aorus Pro	|[Link](https://github.com/blacklizard/gigabyte-z390-aorus-pro-wifi-hackintosh-opencore)	|		|		|
| ASRock B460 PG4	|[Link](https://github.com/Forne/oc-ASRock-B460-PG4)	|		|		|
| Gigabyte Z390M	|[Link](https://github.com/revunix/GIGABYTE-Z390M)	|		|		|
| MSI Pro VDH Max	|[Link](https://github.com/sileshn/Ryzentosh)	|		|		|
| Asus Strix X570-I	|[Link](https://github.com/aluveitie/RyzenMacPro)	|		|		|
| Gigabytes Z390i Pro Wifi	|[Link](https://github.com/k0Iry/opencore_z390i-pro-wifi_i7-9700k_rx580)	|		|		|
| MSI MAG B460M MORTAR|[Link](https://github.com/maemual/MSI-B460M-10700-5500XT)	|		|		|
| Gigabyte Z170X-Gaming	|[Link](https://github.com/barijaona/OpenCore_GA-Z170X-Gaming5)	|		|		|
| Asus Prime Z390A	|[Link](https://github.com/m4ary/OpenCore-Big-Sur-Asus-Prime-Z390A_i7-9700K_RX580)	|		|		|
| Gigabyte Z390 GAMING X	|[Link](https://github.com/extric99/Hackintosh-Gigabyte-Z390-GAMING-X-i9-9900k-5700XT)	|		|		|
| Asus PRIME B460I-PLUS 	|[Link](https://github.com/vulgo/prime-b460i-plus-hackintosh)	|		|		|
| MSI Prestige 15 A10SC		|[Link](https://github.com/wgjas2/MSI-Prestige-15-Hackintosh)	|		|		|
| Gigabyte B360M D3H	|[Link](https://github.com/samuelcarreira/Hackintosh-Big-Sur-Gigabyte-B360M-D3H-i3-8100-RX580-BCM943602CS-4K-monitor-OpenCore)	|		|		|
| MSI-B250M PRO-VDH-i5-7500	|[Link](https://gitee.com/akwangl/msi-b250-m-pro-vdh-i5-7500)	|		|		|
| Maxsun B760M Terminator D4	|[Link](https://github.com/nsinm/13400F-B760M-EFI) 	[Link](https://github.com/xiecang/Hackintosh-B760M-12490F-6600xt)	|	| Recommended Wi-Fi card: [BCM94360CD](https://hackintosher.taobao.com) |
| Maxsun MS-B760ITX	|[Link](https://github.com/rbongIO/rbongIO-MaxSun-B760ITX-EFI) [Link](https://github.com/wyfhbb/MAXSUN-B760ITX-D4-Hackintosh)	|	|  |
| MAXSUN Terminator B760M Gaming | [Link](https://github.com/SummerEmber/MAXSUN-Terminator-B760M-Gaming) | | Hackintosh OpenCore EFI |
| Maxsunz790m	|[Link](https://github.com/xxy6910/13700k_z790m_EFI)	|	|	|
| MAXSUN Terminator-Z790M-D5	|[Link](https://github.com/sonojo/Terminator-Z790M-D5)	|	|	|
| JingyueB760i Snow Dream	|[Link](https://github.com/zhongjiachao/JingyueB760i-hackintosh-Opentcore-EFI)	|	|	|
| Jingyue B760M GAMING WIFI V1.0 | [Link](https://github.com/superman2003/b760m-12600kf-rtx5060-tahoe) | | i5-12600KF / RTX 5060 / AX201 / Tahoe 26.7.4 |
| i7-9700KF + ASUS B360-G Gaming | [Link](https://github.com/elieserme/hackintosh) | | RX 6600XT / 32GB / OC 1.0.8 / Tahoe 26.7.3 / SMBIOS MacPro7,1 |
| X99-D3 (Xeon E5-2673 v3 + Radeon Pro VII) | [Link](https://github.com/shilongzhou/X99-D3_EFI) | | Sequoia 15.4.1 / OC REL-108 (RapidEFI setup) / BCM94360 / ALC897 |
| Gigabyte H81M-S2PV | [Link](https://github.com/blu5krins/hackintosh-tahoe-h81m-s2pv) | | Tahoe 26.3 / OC 1.0.5 / Win10 dual boot / FileVault preboot fix |
| ASUS ROG Ally RC71L (handheld) | [Link](https://github.com/0xAnch0r/ROG-ALLY-HACKINTOSH) | | Ryzen Z1 Extreme / Radeon 780M / 16GB / Tahoe 26.7.5 / OC 1.0.8 (experimental, Metal 3) |
| Ering G660I ITX i9-12900HK | [Link](https://github.com/ispace-top/Hackintosh-EFI-Erying-12900hk-ITX-AX210-RX5500XT) | | i9-12900HK / RX 5500XT / AX210 / Sequoia 15.6.1 / OC 1.0.5 |

## Hardware compatibility list

### Intel 11th-14th gen iGPU & AMD Radeon driver support

Driver options for Intel 11th-14th gen (and later) iGPUs and AMD RDNA3 iGPUs on Hackintosh.

#### Intel Iris Xe / UHD 770 (11th-14th Gen)

| Driver | Link | Supported chips | Notes |
| --- | --- | --- | --- |
| WhateverGreen | [acidanthera](https://github.com/acidanthera/WhateverGreen) | Older UHD 620/630 | Most stable option |
| WhateverXe | [b00t0x](https://github.com/b00t0x/WhateverXe) ★370 | Iris Xe (Tiger Lake+) / UHD 770 | Main Metal acceleration path |
| WhateverXe Graphics installer package | [b00t0x](https://github.com/b00t0x/WhateverXe-Graphics) | Iris Xe (Tiger Lake+) / UHD 770 | Official signed .pkg installer (rebuilds AuxKC, does not modify System or snapshots), requires Lilu >= 1.7.2 + AMFIAnchor |
| WhateverXe Patched | [belugaa-01](https://github.com/belugaa-01/WhateverXe-Patched) | 12th/13th Gen extension | 12th/13th Gen extension support |
| WhateverXe Next | [Minorli](https://github.com/Minorli/WhateverXe-Next) | All Intel Xe series | Independent fork |
| WhateverXe Graphics 24H232 | [WangHaoZhengMing](https://github.com/WangHaoZhengMing/WhateverXe-Graphics-24H232-Port) | Tahoe 24H232 | eDP handoff + brightness fix |
| Iris Xe Driver Research | [wallali77666](https://github.com/wallali77666-cyber/iris-xe-macos-driver) | Tiger Lake Gen12 | IXFB/IXRM/Metal-on-Vulkan |
| IrisXeMetal | [zep245](https://github.com/zep245/IrisXeMetal-Driver-macOS) | Tiger Lake Iris Xe (8086:9A49) | Open-source Metal driver, Tahoe |
| Gemini Lake GPU acceleration | [3CatSpam](https://github.com/3CatSpam/macOS-Mojave-Gemini-Lake-Kext) | Gemini Lake (UHD 600/605) | Lilu plugin, Metal/OpenGL (Mojave) |
| XeGuC | [rodgod-rr](https://github.com/rodgod-rr/XeGuC) | Intel Xe (GuC firmware) | Lilu plugin: loads GuC 70 + SLPC frequency scaling |
| WhateverGreen-IceLake-HDMIB | [miyatimusica](https://github.com/miyatimusica/WhateverGreen-IceLake-HDMIB) | Ice Lake LP (DDI B) | Enables Ice Lake HDMI output |
| WTLLegionCpuPower | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionCpuPower) | Arrow Lake (Core Ultra 200HX) | Lilu plugin: real clocks / power, lifts the 30W cap |
| WTLLegionCbmrFix | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionCbmrFix) | Legion 5 15IAX10 and more | OpenCore UEFI driver that fixes the vm_page_validate_no_references kernel panic |
| WTLLegionOpenCore | [watchthelight-labs](https://github.com/watchthelight-labs/WTLLegionOpenCore) | Legion 5 15IAX10 (Core Ultra 9 275HX) | OpenCore 1.0.8 EFI + ACPI / Tahoe 26.7.2 + Sequoia |

**Reference builds:**

| Model | Link | GPU | Notes |
| --- | --- | --- | --- |
| Dell Inspiron 5510 | [ViniciusCostaGrillo](https://github.com/ViniciusCostaGrillo/Hackintosh-Inspiron-5510-IrisXe-Tahoe) | Iris Xe 8086:9A49 | Metal 2 / Tahoe |
| ThinkPad P1 Gen 5 | [khucxtriendev](https://github.com/khucxtriendev/irisxegraphic-i712800h-efi) | i7-12800H | Iris Xe / macOS |
| Alder Lake i5-1235U | [Aniket601](https://github.com/Aniket601/AlderLake-IrisXe-OpenCore) | Iris Xe 8086:46A0 | Metal 2 / OpenCore |
| MSI Tiger Lake i7-1195G7 | [dwiwinarno911](https://github.com/dwiwinarno911/opencore-msi-tigerlake-irisxe) | Iris Xe 8086:9A49 | Xe-LP Metal / Sequoia |
| Dell XPS 13 Plus 9320 | [JulioNectar](https://github.com/JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe) | Raptor Lake Iris Xe | Metal / Tahoe |
| Dell XPS 9720 | [jkbuha](https://github.com/jkbuha/XPS-9720-AlderLake-OpenCore) | i9-12900HK / Iris Xe | Tahoe / OpenCore |
| Lenovo ThinkBook 14+ 2022 | [yangchengwu-1](https://github.com/yangchengwu-1/thinkbook-14p-2022-hackintosh) | i5-12500H | macOS 26 + WhateverXe |
| Lenovo Xiaoxin Air14 IRP8 | [Wtrwx](https://github.com/Wtrwx/Lenovo-Air14-IRP8-Hackintosh) | Experimental | WhateverXe sources |
| ASUS VivoBook X421EA | [khoanguyen1808](https://github.com/khoanguyen1808/ASUS-VivoBook-X421EA-Hackintosh) | Iris Xe 1536MB | Sequoia / QE/CI |
| Samsung Galaxy Book3 Ultra | [vikenzo196](https://github.com/vikenzo196/GalaxyBook3Ultra-Hackintosh) | Iris Xe | Tahoe / 2880x1800 OLED 120Hz |
| X-STATION V2 | [Akariayumu](https://github.com/Akariayumu/xstation-v2-hackintosh) | i7-1165G7 / Iris Xe | Sequoia / changelog |
| Monster Abra A5 V19.2 | [emir34-34](https://github.com/emir34-34/monster-abra-a5-hackintosh) | i5-12500H / Iris Xe | Tahoe |
| dynabook G83/HS | [xiananliu](https://github.com/xiananliu/g83-11gen-hackintosh-tahoe-efi) [yspcn](https://github.com/yspcn/dynabook-g83-hs-1c-shp14b8-hackintosh-efi) | i5-1135G7 | Single Type-C port / onboard 4GB RAM / SHP14B8 screen, Sequoia 15.8.3 | Tahoe / Sequoia / OC 1.0.8 |
| ASUS VivoBook X415JA | [miyatimusica](https://github.com/miyatimusica/EFI-ASUS-X415JA-i5-1035G1) | i5-1035G1 (Ice Lake) | Sequoia |
| ASUS ROG Strix SCAR 18 G835LXG | [saeckl](https://github.com/saeckl/ROG-Strix-SCAR18-G835LXG-macOS) | UHD / Iris Xe | Tahoe / TAS2781 speaker driver |
| ASUS TUF F16 FX607JVB | [mahmu78](https://github.com/mahmu78/ASUS-TUF-Gaming-F16-FX607JVB-Hackintosh) | Core 5 210H | Sequoia / WIP |
| ThinkBook 14+ 2024 | [samwu07](https://github.com/samwu07/xegfx-thinkbook14plus-mtl) | Meteor Lake 7D55 | XeGfx desktop compositing |
| ASUS Vivobook X513EP | [Soumyo78](https://github.com/Soumyo78/macOS-Tahoe-Asus-Vivobook-X513EP) | i7-1165G7 / Iris Xe | Tahoe / OpenCore |
| Dell XPS 13 Plus 9320 (Raptor) | [jkbuha](https://github.com/jkbuha/XPS-9320-RaptorLake-OpenCore) | i7-1360P / Iris Xe | Tahoe / WhateverXe |
| Dell XPS 17 9720 | [jkbuha](https://github.com/jkbuha/XPS-9720-AlderLake-OpenCore) | i9-12900HK / Iris Xe | Tahoe / eGPU |
| Dell OptiPlex Micro 12700T | [palermostest25](https://github.com/palermostest25/dell-optiplex-micro-12700t-hackintosh) | i7-12700T / UHD 770 | Tahoe / WhateverXe |
| Lenovo ThinkPad T15 Gen2 | [manojbarot1](https://github.com/manojbarot1/lenovo-T15-Gen2-hackintosh) | Tiger Lake / Iris Xe | Ventura / WhateverXe |
| Dynabook G83 | [Kansamu216](https://github.com/Kansamu216/dynabook-g83-macos-tahoe) [ershixiongdi-spec](https://github.com/ershixiongdi-spec/G83-Hackintosh) | PORTEGE X30L-J / Iris Xe | Dual-system / single-system toolkit v1.4.0 | Tahoe / WhateverXe |
| HP EliteBook 830 G8 | [abdulrahman-software](https://github.com/abdulrahman-software/HP-Elitebook-G8-830-11th-gen-EFI) | 11th Gen / Iris Xe | Big Sur / WhateverXe |
| Alder Lake-H MoDT | [yuanyiHY](https://github.com/yuanyiHY/opencore-alder-lake-h-modt) | i7-13500H / Iris Xe | Tahoe / OpenCore |
| ThinkBook 14 G5+ IRH | [mengguizzz](https://github.com/mengguizzz/ThinkBook14-G5-IRH-Hackintosh-Tahoe) | i5-13500H / Iris Xe | Tahoe / WhateverXe |

#### Intel Core Ultra iGPU (Meteor Lake / Arrow Lake)

Driver options for Intel 14th gen (Meteor Lake) and 200-series (Arrow Lake) Core Ultra iGPUs (Xe-LPG / Xe2):

| Driver | Link | Supported chips | Notes |
| --- | --- | --- | --- |
| WTLIntelGfx | [watchthelight-labs](https://github.com/watchthelight-labs/WTLIntelGfx) ★66 | Meteor Lake / Arrow Lake / Core Ultra | Metal + Vulkan, ported from the Linux i915 driver |
| XEGFX-MIGRATE | [change-48](https://github.com/change-48/XEGFX-MIGRATE) | Xe-LPG (Arrow Lake) | macOS 26 desktop compositing / Vulkan |
| ArrowWhatever | [Mountainatic](https://github.com/Mountainatic/ArrowWhatever) | Core Ultra 9 275HX | Experimental, XeGfx + XeMTL + Mesa ANV |
| ArcMTL | [longurara](https://github.com/longurara/ArcMTL) | Intel Arc / Meteor Lake / Xe-LPG | Metal 3 + Vulkan 1.3 |
| Meteor Lake Xe-LPG | [VedCloud](https://github.com/VedCloud/Meteor-Lake-Xe-LPG-Metal-Graphics) | Meteor Lake Xe-LPG | Metal / Vulkan translation layer |
| CoreUltraGraphics | [VedCloud2](https://github.com/VedCloud2/CoreUltraGraphics) | Core Ultra (Xe-LPG) | IOKit kext base driver |
| Latitude 5450 MTL | [zeyadhost](https://github.com/zeyadhost/latitude-5450-meteor-lake-macos) | Meteor Lake | macOS Metal driver |

**Reference builds:**

| Model | Link | CPU | GPU | Notes |
| --- | --- | --- | --- | --- |
| ThinkBook 14+ 2024 | [samwu07](https://github.com/samwu07/xegfx-thinkbook14plus-mtl) | Meteor Lake 7D55 | Xe-LPG | XeGfx desktop compositing |
| Arrow Lake 245K | [ydd1126](https://github.com/ydd1126/skybreak) | Core Ultra 245K | Xe2 + RTX 3070 | macOS Tahoe |
| Z890 AERO G + 285K | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-Z890-AERO-G-CORE-ULTRA-9-285K-2x-RX6600-DUAL-GPU-PUBLIC) | Core Ultra 9 285K | Xe2 + dual RX 6600 | Dual GPU |

#### Intel Arc discrete GPUs (Xe2 / Battlemage)

Metal driver options for Intel Arc discrete GPUs (DG2/Battlemage) on macOS. It is derived from nullmoth's Metal plugin stack and reuses Mesa ANV (Vulkan) underneath.

| Project | Link | Supported GPUs | Notes |
| --- | --- | --- | --- |
| intel-gpu-macos-driver | [yusufklncc](https://github.com/yusufklncc/intel-gpu-macos-driver) ★11 | **Arc B580** (8086:E20B) tested / **B570** (E20C) from 0.1.4<br />Pro B60 (E211) / Pro B50 (E212) next release<br />Pro B70 (E223) needs boot-arg `-intelxe_allow_g31` | Linux `xe`-style kernel driver + Mesa ANV + Metal-on-Vulkan + VideoToolbox |
| ArcXe | [ctytech](https://github.com/ctytech/arcxe) | Arc A series DG2 (A750/A770/A580/A380/A310 + mobile) | Experimental: verified on a physical A750 and in a VM; needs relaxed SIP + AMFI code signing off |

**Stack:**

```
Metal / WindowServer / OpenGL / OpenCL
        │  NVMTLDriver.bundle (nullmoth Metal plugin, AIR→SPIR-V)
        │  Mesa ANV (libvulkan_intel.dylib) — Vulkan + Vulkan Video
        │  NMXAccel.kext / NMXAGDC.kext (IOAccelerator / display pipeline)
        │  IntelXeFB.kext (IOFramebuffer: modes / EDID / VRR / page flip)
        ▼  IntelXe.kext (GuC/HuC, GGTT/PPGTT, VRAM, engines, xe uAPI)
   Intel Arc GPU (BMG-G21)
```

**Support matrix and measured data:**

| Project | Status |
| --- | --- |
| macOS | 26 Tahoe (measured on 26.7.1) · 15 Sequoia (same build, not retested) · x86_64 only |
| Hardware requirements | OpenCore + Above 4G Decoding + Resizable BAR; single DisplayPort display |
| Test platform | Z790 + i7-14700K |
| Desktop | GPU compositing, 165fps window dragging / 180Hz, VRR, HiDPI, hardware cursor, sleep/wake |
| Geekbench 7 | Metal **95.7k** · OpenCL **85.5k** (about 86% / 79% of Windows Vulkan/OpenCL) |
| Metal 3 | Apps / Chrome / games; including ray tracing (`intel-rt`); on-disk shader cache |
| OpenGL / OpenCL | Via Apple GL-over-Metal, OpenCL-over-Metal; optional native GL through Zink |
| Vulkan | Mesa ANV; optional `-vulkan.zip` for Wine DXVK / vkd3d-proton |
| Video | H.264 / HEVC / AV1 / VP9 decode (4K bit-exact and faster than Windows); H.264 / HEVC / AV1 encode |
| Hybrid CPU | 12th-14th gen / Arrow Lake: optional `HybridPM.kext` (Lilu plugin) restores full P-core clocks |

**Installation notes:**

1. Install macOS first with an ordinary OpenCore EFI (the installer drives the display through GPU firmware, no iGPU needed)
2. Adjust `config.plist`: relax SIP, AMFI boot-arg, two quirks, `ReconnectGraphicsOnConnect = false`
3. Install the **IntelXe Manager** app (download the matching version, verify the signature, rollback supported)
4. Add `IntelXe.kext` and the GPU ACPI path table to the EFI, then plug the display into the card after reboot

> ⚠️ **Experimental**: requires relaxed system security (SIP/AMFI, unsigned kexts); a failed build can leave the machine unbootable. Prepare a bootable OpenCore USB first; `./install.sh --undo` reverts before installing. Only the B580 is verified on real hardware, and only a single DisplayPort display is supported.

**Known limitations:**

- macOS cannot map a BAR larger than 1GB, so only 1GB of the 12GB VRAM is visible to the CPU
- A second display is not supported yet
- Until it is copied to the system volume, Safari falls back to software rendering (some CSS filter elements do not render)
- The first login after installation recompiles shaders, so the first few seconds stutter
- The GuC low-latency hint is off by default (enabling it occasionally triggers `MEMORY_CAT_ERROR`)
- Command-line tools (ffmpeg) that encode with VideoToolbox in the first session do not see the encoder

**Related projects:**

| Project | Link | Notes |
| --- | --- | --- |
| nullmoth | [nullmoth](https://github.com/nullmoth/nvidia-macos-driver) | Metal plugin / AIR→SPIR-V translator / source of the accel kext |
| metal2vulkan | [steelbrain](https://github.com/steelbrain/metal2vulkan) | Translator prototype |
| Mesa ANV | [mesa3d.org](https://mesa3d.org) | Vulkan driver |
| ArcMTL | [longurara](https://github.com/longurara/ArcMTL) | Separate Arc / Xe-LPG attempt |

#### AMD Radeon (all supported)

| Driver | Link | Supported chips | Notes |
| --- | --- | --- | --- |
| NootRX | [ChefKissInc](https://github.com/ChefKissInc/NootRX) | RX 5000/6000/7000 (RDNA/RDNA2/RDNA3) | Main discrete GPU driver |
| NootedRed | [ChefKissInc](https://github.com/ChefKissInc/NootedRed) | iGPU | iGPU support |
| RX 780M Hackintosh | [OscarrWu](https://github.com/OscarrWu/780m-hackintosh) | 780M (RDNA3) | Native kext, powers up PSP/SMU/GPU directly |
| nullarc | [luuumi-dev](https://github.com/luuumi-dev/nullarc) | 780M | Metal / WindowServer 120Hz / Vulkan |
| RX 9070 RDNA4 | [RX4Darwin](https://github.com/RX4Darwin/AMDRadeonRDNA4) | RX 9060/9060 XT/9070/9070 GRE/AI PRO R9700 (RDNA4) | Lilu plugin, native Metal/OpenGL/Vulkan (paravirtual GPU optional) |
| Navi3Darwin | [vv1raq](https://github.com/vv1raq/Navi3Darwin) | RX 7000 series (RDNA3 Navi 31/32/33) | Experimental RDNA3 driver written from scratch |
| RX 9070 / 9060 XT driver collection | [ekremx25](https://github.com/ekremx25/9070XT-9060XT-Hackintosh-macOS) [ekremx25/macOS27](https://github.com/ekremx25/9070XT-Hackintosh-macOS27) | RX 9070 / 9070 XT / 9060 XT (RDNA4) | Kernel driver + distribution tooling |
| RX 9070 XT build log | [806118964](https://github.com/806118964/rx9070xt-macos-tahoe) | RX 9070 XT (Navi 48) | ZooTycoon on a Ryzen 7 9850X3D running Tahoe 26.7.3 |
| PolarisPro | [exo273](https://github.com/exo273/PolarisPro) | Polaris gfx803 (RX 470/480/570/580) | Metal 3/4 driver written in Rust (in development) |
| Radeon 890M (Strix Point) | [thanhnndev](https://github.com/thanhnndev/strix-890m-macos) | Radeon 890M (Strix Point) | Driver stack + install/verify docs |
| RX 7900 XT | [leolivm](https://github.com/leolivm/vermilion) | RX 7900 XT (RDNA3) | High refresh rate / multi-monitor |
| AMDGPU macOS | [lemonade-sdk](https://github.com/lemonade-sdk/mac_linuxgpu) | All AMD Radeon | Port of the Linux amdgpu driver |
| RedNavi (RX 7800 XT) | [rednavi-devs](https://github.com/rednavi-devs/RedNavi) ★46 | RDNA3 Navi 32/33 (RX 7800 XT / 7700 XT / 7600) | Native display + Vulkan (RADV) + Metal, experimental Beta (SIP must be disabled); former Helemen7 repository relocated |
| RX 9060 XT driver | [pastasugo89](https://github.com/pastasugo89/RX9060XT_macOS_driver) | RX 9060 XT (Navi 44) | Experimental Metal driver |
| Tahiti VCE encoding | [Fedex2002](https://github.com/Fedex2002/tahiti-vce-macos) | Tahiti series (HD 7000/R9) | H.264 hardware encoding + OCLP |
| Radeon 680M RembrandtGfx | [wzh4869](https://github.com/wzh4869/Radeon-680M-Hackintosh) | 680M (Rembrandt,rev 02/c7)| Source snapshot + compatibility patches + test tools, Tahoe 26.7.2 / 25G332 / 120Hz internal display |
| Radeonized (upstream for Rembrandt) | [FranciumOS-org](https://github.com/FranciumOS-org/Radeonized) | 680M / 660M (Rembrandt,1002:1681)| Official kext + Lilu plugin + Framebuffer trio, Sequoia / Tahoe, MIT |
| 660M Metal | [rthh21](https://github.com/rthh21/660m-Metal) | Radeon 660M (Rembrandt)| Lilu plugin that runs the Navi 23 driver stack on the 660M, Tahoe 26.7 / OC 1.0.8 |
| ninpia (full-stack) | [lhdswl](https://github.com/lhdswl/ninpia) | 780M / 760M / 740M (Phoenix / Hawk Point)| Clean-Room MIT full-stack driver: kernel scheduling + ProMotion DRR + video, Tahoe 26.x |
| Strix Point Radeon | [Shrewdzl](https://github.com/Shrewdzl/strix-point-radeon-macos) | Radeon 880M / 890M (Strix Point
| hackbook-radeon | [aalmamunsikder](https://github.com/aalmamunsikder/hackbook-radeon) | RX 6000 series | Free macOS graphics driver |,RDNA 3.5)| preview stage, AI-assisted, experimental |

**Reference builds:**

| Model | Link | CPU | GPU | Notes |
| --- | --- | --- | --- | --- |
| GPD Win Max 2 | [caoshiyuan0211](https://github.com/caoshiyuan0211-blip/winmax2-2022-6800u-hackintosh) | Ryzen 7 6800U | 680M | Sequoia / Metal |
| NucBox M8 | [youngminz](https://github.com/youngminz/m8-hackintosh) | Ryzen 5 6650H | 660M | RembrandtGfx / Metal |
| ADVAN Workmate 1405 | [Budhycc](https://github.com/Budhycc/ADVAN-Workmate-1405) [OC 1.0.8 Edition](https://github.com/Budhycc/ADVAN-Workmate-1405-Ryzen5-3500U-OpenCore-HackinTosh) | Ryzen 5 3500U | Vega 8 | NootedRed 0.9.0 / Sequoia 15.8.3 / SMBIOS MacBookPro16,3 / also includes the OC 1.0.8 edition (unresolved conflict marker left over in the README) |
| ADVAN Workplus 1701 | [madesukradi00](https://github.com/madesukradi00/AdvanWorkplus-Hackintosh) [GeZaM8](https://github.com/GeZaM8/hackintosh-advan-workplus) | Ryzen 5 6600H | Radeon 660M | 660m-Metal / MT7922 / Tahoe 26.7 |
| ThinkPad T495s | [vluncasu](https://github.com/vluncasu/ThinkPad-T495s-macOS) | Ryzen 7 3700U | Vega 10 | NootedRed |
| Ryzen 5700U | [luuconghoangnam](https://github.com/luuconghoangnam/hckintosh_AMD_MacOS13) | Ryzen 7 5700U | iGPU | NootedRed |
| MECHREVO Wujie15XA | [QiRanChenk](https://github.com/QiRanChenk/MECHREVO-WUJIE15XA-8745HS-Hackintosh) | Ryzen 7 8745HS | 780M | macOS Tahoe |
| MECHREVO Wujie14X Pro | [gg723](https://github.com/gg723/Wujie-14X-Pro-Hackintosh) | Ryzen 7 H255 | 780M | macOS Tahoe |
| MECHREVO Wujie14XA (8745HS) | [jonnnnnny](https://github.com/jonnnnnny/WUJIE14XA-8745HS-Hackintosh-EFI) | 8745HS / 780M | Tahoe / extended from the 15XA 8745HS |
| Tongfang 7840HS | [kevin8717](https://github.com/kevin8717/TongFang-7840HS-Hackintosh) | Ryzen 7 7840HS | 780M | macOS 26 |
| Mechrevo Wujie 14 7840HS | [bbbbrt](https://github.com/bbbbrt/mechrevo-wujie14pro-7840hs-780m-hackintosh-efi) | Ryzen 7 7840HS | 780M | EFI |
| Firebat U6C | [luuumi-dev](https://github.com/luuumi-dev/firebat-u6c-hackintosh-efi) | Ryzen 7 H 255 | 780M | Sonoma |
| Corsair A1600 Voyager | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-CORSAIR-a1600-RYZEN-7-6800HS-dGPU-RX6800M-AX210NGW-20261105-PUBLIC) | Ryzen 7 6800HS | RX 6800M | Sequoia |
| B850M + 9600X | [icliberen](https://github.com/icliberen/hackintosh-opencore-sequoia-tahoe-msi_b850m_g-ryzen5_9600x-rx570-rx5500xt) | Ryzen 5 9600X | RX 570 / RX 5500 XT | Sequoia / Tahoe |
| B450 + 5600G | [n4zguu1](https://github.com/n4zguu1/Rayzen-dGPU-B450-hackintosh) | Ryzen 5 5600G | RX 580 | B450 with dGPU |
| B650M + 7950X | [akirakani-kei](https://github.com/akirakani-kei/7950X-6650XT-B650M-Hackintosh) | Ryzen 9 7950X | RX 6650 XT | B650M |
| B550M + 5700X | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-B550M-DS3H-RYZEN-7-5700X-RX-6600XT-20260508-PUBLIC) | Ryzen 7 5700X | RX 6600 XT | B550M / Tahoe |
| A320M + 5500X3D | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-ASUS-PRIME-A320M-A-AMD-RYZEN-5-5500X3D-RX-6600-WITHOUT-WIFI-20260617-PUBLIC) | Ryzen 5 5500X3D | RX 6600 | A320M / Tahoe |
| X870E + 7700 | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-MSI-X870E-GAMING-PLUS-WIFI-RYZEN-7-7700-RX-6600-20260310-PUBLIC) | Ryzen 7 7700 | RX 6600 | X870E / Tahoe |
| X399 + 2920X | [luchina-gabriel](https://github.com/luchina-gabriel/EFI-GIGABYTE-X399-DESIGNARE-EX-THREADRIPPER-2920X-RX-5700-XT-BCM94360CD-AIRDROP-20261006-PUBLIC) | Threadripper 2920X | RX 5700 XT | X399 / AirDrop |
| m75q Gen3 | [BensonJia](https://github.com/BensonJia/Hackintosh_m75q_gen3_perfect) | Ryzen 7 5700G | Pro WX4100 | Lenovo mini PC |
| MSI Bravo 15 B7ED | [vodangtue](https://github.com/vodangtue/Hackintosh-MSI-Bravo15-Radeon660M) | Ryzen 5 7535HS | **660M** | Tahoe acceleration / audio / Wi-Fi |
| WOOKING X15 | [atp-gh](https://github.com/atp-gh/EFI-WOOKING-X15-8745HS-780m-OpenCore-Hackintosh) | Ryzen 7 8745HS | 780M | OpenCore |
| MECHREVO Wujie14XA | [oboyoqknuuy29414](https://github.com/oboyoqknuuy29414-bit/wujie14xa-hackintosh) | Ryzen 7 H 255 | 780M | Install and troubleshooting docs |
| MSI Bravo 15 C7VFKP | [miladtahanian](https://github.com/miladtahanian/MSI-Bravo-15-C7VFKP-macOS-Tahoe-EFI) | Ryzen 7 7735HS | iGPU | Tahoe EFI |
| Beelink SER 5800H | [fenghelao](https://github.com/fenghelao/Hackintosh-Beelink-SER-5800H-Tahoe) | Ryzen 7 5800H | Vega | NootedRed / AX200 |
| AMD Athlon PRO 300U | [lorzzn](https://github.com/lorzzn/300u-hackintosh-15) | Athlon PRO 300U | Vega | mini PC / NootedRed |
| K8 mini PC (Ryzen 7 H 255) | [izerok](https://github.com/izerok/k8-tahoe-hackintosh) | 780M | Zen4 xHCI fix | Tahoe |
| Tianbei GEM12 | [pcdgck](https://github.com/pcdgck/gem12-tahoe-hackintosh) | Ryzen 7 8845HS / 780M | nullarc 780M + AX210 | Tahoe |
| Tianbei G-FLIP | [BreakHash](https://github.com/BreakHash/g-flip-8945hs-hackintosh) | Ryzen 9 PRO 8945HS / 780M | 4K HiDPI / nullarc |
| Mechrevo Wujie S mini (F7BSC) | [sfyyy](https://github.com/sfyyy/mechrevo-f7bsc-hackintosh) | Ryzen 7 7840H | macOS 26 + driver patches |
| MECHREVO Wujie14 2023 (R7-7735H) | [zhengyun21](https://github.com/zhengyun21/MECHREVO-WUJIE-14-2023-R7-7735H-Hackintosh-OpenCore) | Ryzen 7 7735H / 680M | AX210 / Sequoia |
| ThinkPad AMD | [ThinkDifferentInc](https://github.com/ThinkDifferentInc/ThinkPad-AMD) | All Ryzen | iGPU | Pre-baked Tahoe EFI |
| LenovoXiaoxin Air 14 ARE 2020 | [Link](https://github.com/SilenceCheung/Lenovo-XiaoXin-Air-14-ARE-2020-Hackintosh) | | Ryzen 5 PRO 4650U / RTL8822CE | Sequoia Metal 3 |
| ASUS ROG Zephyrus G14 2024 (GA403WM) | [Link](https://github.com/thanhnndev/ga403wm-hackintosh) | | Ryzen AI 9 HX 370 / MT7925 | AMD xHCI USB fix |
| Radeon 610M (Mendocino) | [RLuf](https://github.com/RLuf/hackintosh-radeon-610m-sequoia) | Radeon 610M (Mendocino) | Metal 3 acceleration + GPU-composited display / Sequoia 15.8.1 |
| MECHREVO Xingyao14 (Ryzen AI 9 H 365) | [Link](https://github.com/Shrewdzl/MECHREVO-XingYao14-H365-macOS26-EFI) | | Ryzen AI 9 H 365 / Radeon 880M | macOS 26 |
| Lenovo LOQ 15AHP10 | [Link](https://github.com/burugou05-wq/Lenovo-LOQ-15AHP10-Hackintosh) | | Ryzen 7 250 / RTX 5060 | Sequoia |
| Lenovo IdeaPad 330-15ARR | [Link](https://github.com/Mithun-S-0071/Lenovo-330-15ARR-Hackintosh-Tahoe) | Ryzen 5 2500U | Vega 8 | NootedRed / Tahoe Recovery |
| Lenovo Xiaoxin Pro 14 2021 Ryzen Edition (82MS) | [Link](https://github.com/LACHENNG/EFI) | Ryzen 7 5800H | Vega 8 (Cezanne) | NootedRed fork v0.9.0-pre / OC 1.0.1 / multiple switchable CSM configs |
| COLORFIRE B650M + 9900X + RX 7800 XT | [Link](https://github.com/KawaiiHachimi/B650M-9900X-7800XT-hackintosh) | | Ryzen 9 9900X / RX 7800 XT (Navi 32) | Tahoe 26.7.x |
| RX 7700 XT (Navi 32) | [sahilvekariya27-arch](https://github.com/sahilvekariya27-arch/Hackintosh7700XT-Public) | — | RX 7700 XT | Metal 3 / Mesa RADV / Tahoe 26.7.3 |


### NVIDIA (NullMoth driver)

NVIDIA GPUs get Metal acceleration on Hackintosh through the NullMoth / nvidia-macos-driver project. Below are the builds and projects based on that driver:

#### NVIDIA drivers & tools

| Project | Link | Notes |
| --- | --- | --- |
| **nvidia-macos-driver** | [nullmoth](https://github.com/nullmoth/nvidia-macos-driver) ★4653 | **Main driver repository** (original author), the Metal driver itself |
| **Liberator** | [nullmoth](https://github.com/nullmoth/liberator) ★178 | **macOS 27 install/upgrade tool**: migrates an OpenCore PC + NullMoth NVIDIA driver from macOS 15/26 to macOS 27 (Golden Gate) with one-click Prepare / Cancel / Remove, beta stage |
| NullMoth 1401 | [nullmoth](https://github.com/nullmoth/1401) | Base tooling for building the first macOS install on a PC |
| optC CI | [nvdorman](https://github.com/nvdorman/nvidia-macos-optc-ci) | NullMoth v3.0 hybrid kext build CI |
| NullMoth Audio | [emirercan3459](https://github.com/emirercan3459/nullmoth-nvidia-audio) | NVIDIA audio support |
| nvmweb mirror | [kir001684](https://github.com/kir001684-svg/nvmweb) | Driver repository |
| nvidia-macos-driver (derivative/mirror) | [riyueGHB](https://github.com/riyueGHB/nvidia-macos-driver) [Abdelhameed123](https://github.com/Abdelhameed123/nvidia-macos-driver) | Unofficial forks: backup/derivative repos of nullmoth/nvidia-macos-driver |
| GPU Monitor | [moesuito](https://github.com/moesuito/gpu-monitor) | macOS menu-bar NVIDIA monitor |
| nvoffload | [anoshmisiosdev](https://github.com/anoshmisiosdev/nvoffload) | Muxless laptop offscreen rendering |
| 3060 NVENC | [dixtdf](https://github.com/dixtdf/nvidia-macos-driver-3060-nvenc) | RTX 3060 H.264 NVENC experiment |
| GreenMetal | [Johncall20](https://github.com/Johncall20/GreenMetal) | Maxwell GTX 960 Metal experiment |
| OpenNVDA | [bdwithganesh](https://github.com/bdwithganesh/OpenNVDA) | RTX 4080 4K / Vulkan / NVDEC / Metal |
| RTXmacOC | [milcorix](https://github.com/milcorix/RTXmacOC) | All NVIDIA RTX generations |
| OpenCore+NullMoth CLI | [joseteo](https://github.com/joseteo/nvidia-macos-opencore) | Rust CLI auto-configuration |
| RTXDarwin | [OneDeadMachine-Dev](https://github.com/OneDeadMachine-Dev/RTXDarwin) | RTX 3060 open-source driver research (Tahoe) |
| NVDAAL Driver | [gabrielmaialva33](https://github.com/gabrielmaialva33/NVDAAL-Driver) | RTX 40-series compute driver (AI/ML) |
| Hackintosh-cuda | [GeekAudio](https://github.com/GeekAudio/Hackintosh-cuda) | Local LLMs on NVIDIA under Intel x86-64 macOS: llama.cpp + CUDA compatibility layer + NVK (RTX 3080 / 4060 Ti / 5080 / 5060) |
| nv-uefi-unlocker | [physicsdolphin](https://github.com/physicsdolphin/nv-uefi-unlocker) ★3112 | UEFI pre-driver: unlocks NVIDIA GPUs (Windows/Linux/Hackintosh) |
| tauri-silicon-driver | [storm6674](https://github.com/storm6674/tauri-silicon-driver) | Deployment layer for the NullMoth kernel modules: GUI installer + automatic OpenCore injection / VRAM scaling / rollback |
| gputemp-macos | [Game-5040](https://github.com/Game-5040/gputemp-macos) | Reads Blackwell (RTX 50 series) laptop GPU temperatures |
| SidecarFix-NV | [KSLengYu](https://github.com/KSLengYu/SidecarFix-NV) | Enables wired Sidecar under the NullMoth driver |
| SMCNvidiaGPU | [zzzyy678](https://github.com/zzzyy678/SMCNvidiaGPU) | VirtualSMC plugin: NVIDIA temperature/power sensors |
| NVIDIA OpenGL fix | [as777-cyber](https://github.com/as777-cyber/hackintosh-nvidia-opengl-fix) | Hackintosh NVIDIA OpenGL fix |
| Mirra | [eiyuumiru](https://github.com/eiyuumiru/Mirra) | Native iPhone Mirroring client for Hackintosh |
| hack-touchid | [hackintosh-user](https://github.com/hackintosh-user/hack-touchid) | Touch ID support on Hackintosh (client) |
| SimpleNvGpu | [ItzVyral](https://github.com/ItzVyral/SimpleNvGpu) | Experimental RTX 5070 Ti (Blackwell) driver: IOKit kext + Metal→Vulkan layer / macOS 26 |
| GT 710 Kepler Tahoe | [leonardo221](https://github.com/leonardo221/gt710-kepler-tahoe) | GT 710 2GB Kepler / Metal 2 / Tahoe 26.7.3 / AMFIPass config (Portuguese guide) |
| MX250 Pascal Metal | [nerimoe](https://github.com/nerimoe/pascal-macos) | MX250 (GP108) | Headless Metal compute / off-screen rendering, Sequoia / Tahoe (single-machine experiment) |
| intel-mac-cuda | [buyddy](https://github.com/buyddy/intel-mac-cuda) | Run CUDA local models on NVIDIA RTX under an Intel Mac / Hackintosh: kext + userspace firmware service + macuda branch (llama.cpp / whisper.cpp / stable-diffusion.cpp), v0.2.2 |
| ToshLLM | [engeldlgado](https://github.com/engeldlgado/toshllm) ★299 | Native local LLM inference on an Intel Mac + AMD dGPU (SwiftUI + Metal acceleration, fixes garbled output and slow PCIe weight reads on AMD cards), macOS 14+ |
| ToshLLM Metal branch | [Simonoonn](https://github.com/Simonoonn/toshllm-metal) | Personal fork of upstream: local video generation on an AMD Hackintosh (R5 3600 + RX 6800 16GB) with MiniMax-H3 / Wan 2.2 5B, fully Chinese UI |
| PolyStrata-mc | [buyddy](https://github.com/buyddy/PolyStrata-mc) | Port of the PolyStrata strata-poly inference engine: RTX 30 series through intel-mac-cuda, AMD GPU handles Metal encoding, tested on RTX 3090 |
| QEmac | [buyddy](https://github.com/buyddy/QEmac) | Port of QEngine 1.7.4: runs Qwen4-35B-A3B on an RTX 3090 over a direct CUDA shim |


### Wi-Fi card support list

Driver support, feature matrix and reference projects for Wi-Fi cards by vendor on Hackintosh.

#### Broadcom

| Chip | Driver | Continuity | Notes |
| --- | --- | --- | --- |
| BCM94360Z4 | Native (en0) | ✅ AirDrop / Handoff | Most mature Hackintosh Wi-Fi option; PCIe-to-M.2 card, widely stocked on Taobao |
| BCM94360CD | Native | ✅ | Common in MacBooks; the PCIe-to-USB version works externally |
| BCM943602 | Native | ✅ | Newer chip, some M.2 cards |
| BCM94391 / BCM94360 series | Native | ✅ | Built into older Macs |
| BCM series (others) | Native | ⚠️ Partial | Most BCM94xx cards are recognized by the AirPort driver |

> **Tip**: the Broadcom BCM94360Z4 is the first choice for Hackintosh, with full iMessage / AirDrop / Handoff / AirPlay support.

Reference projects:

| Project | Link | Notes |
| --- | --- | --- |
| BroadcomVTD-Tahoe | [kgp-macPro](https://github.com/kgp-macPro/BroadcomVTD-Tahoe) | Lilu plugin for legacy Broadcom cards with AppleVTD/IOMMU enabled (Tahoe) |
| WiFiTahoeBridge | [hamedafra](https://github.com/hamedafra/WiFiTahoeBridge) | BCM4360 Wi-Fi + AirDrop (AWDL) Lilu kext, no OCLP root patch needed |

#### Intel

| Chip | Driver | Continuity | Notes |
| --- | --- | --- | --- |
| AX200 / AX201 / AX210 / AX211 | [AirportItlwm](https://github.com/OpenIntelWireless/itlwm) + [HeliPort](https://github.com/OpenIntelWireless/HeliPort) | ⚠️ AirDrop limited | 802.11ax, WPA2/WPA3, the most common Intel M.2 option |
| BE200 / BE201 (WiFi 7) | [AirportItlwm Tahoe branch](https://github.com/kgp-macPro/AirportItlwm-Tahoe) / [Eric fork](https://github.com/Ersiter/Eric-AirportItlwm) | ⚠️ Experimental | Wi-Fi 7 / 6GHz, bring-up in progress on Tahoe 26 |
| 802.11ac (8260/8265 etc.) | AirportItlwm | ⚠️ | 802.11n/ac, older but still usable |
| AX210S (PCIe) | AirportItlwm | ⚠️ | No need to relax Apple Secure Boot |

Reference projects:

| Project | Link | Notes |
| --- | --- | --- |
| OpenIntelWireless/itlwm | [Link](https://github.com/OpenIntelWireless/itlwm) | Official Intel Wi-Fi driver repository |
| OpenIntelWireless/HeliPort | [Link](https://github.com/OpenIntelWireless/HeliPort) | Intel Wi-Fi client |
| Eric-AirportItlwm | [Ersiter](https://github.com/Ersiter/Eric-AirportItlwm) | 802.11n ~ WiFi 7 (BE200/BE201) |
| AirportItlwm Tahoe | [kgp-macPro](https://github.com/kgp-macPro/AirportItlwm-Tahoe) | Tahoe + AppleVTD/IOMMU |
| AX210 AirDrop fix | [kevineduardo](https://github.com/kevineduardo/ax210-airdrop-awdl-hackintosh) | AirDrop/AWDL + BlueTool |
| Intel AX210 guide | [perez987](https://github.com/perez987/Intel-AX210-on-Sonoma-Sequoia-Tahoe) | AX210S PCIe all versions |
| ForbiddenItlwm | [retropineaple](https://github.com/retropineaple/ForbiddenItlwm) | Intel Wi-Fi AirDrop experiment |
| AX200 Bluetooth fix | [iceworld009](https://github.com/iceworld009/ax200-bt-macos) | AX200 BT/AirDrop/Handoff/clipboard |
| AirportItlwm (Continuity) | [minhnhan-tran](https://github.com/minhnhan-tran/AirportItlwm) | Universal clipboard / Handoff / iPhone hotspot |
| IntelBTUnified | [laguillo](https://github.com/laguillo/IntelBTUnified) | Unified Intel Bluetooth kext (firmware included) |
| AirportItlwm-Continuity | [YPuddin-Neko](https://github.com/YPuddin-Neko/AirportItlwm-Continuity) | Sequoia 15.2–15.8 only: AirportItlwm_Sequoia 2.5.13 uses the native IO80211Family V2 for full AWDL Continuity (no OCLP downgrade patch) + BlueToolFixup 2.7.4 |

#### MediaTek

| Chip | Driver | Continuity | Notes |
| --- | --- | --- | --- |
| MT7921 / MT7922 / RZ616 | [AirportMtkWlan](https://github.com/Arxusion/AirportMtkWlan) | ⚠️ Experimental | Common in laptops, Tahoe/Sequoia |
| MT7921 / MT7922 AWDL | [AirportMtk-AWDL](https://github.com/Arxusion/AirportMtk-AWDL) | ✅ | AirDrop / Continuity support |
| MT7925 | [WTLWireless](https://github.com/watchthelight-labs/WTLNvidiaGfx) | ⚠️ | Muxless laptop |
| MT7922 / RZ616 (WiFi 6) | [YYavicWiFi](https://github.com/yusufcanyavic/YYavicWiFi) | ⚠️ Experimental | 802.11ax / 2x2 / 160MHz,Sequoia + Tahoe |
| MT7921 Bluetooth (Tahoe) | [MT7921-Bluetooth-Tahoe](https://github.com/sl520987456/MT7921-Bluetooth-Tahoe) | — | Foxconn 0489:E0CD, bluetoothd SRS mode |
| MT Bluetooth fix | [WTLLegionBtFix](https://github.com/watchthelight-labs/WTLLegionBtFix) | — | bluetoothd memory patch (26.7.1/26.7.2) |

#### Realtek

| Chip | Driver | Continuity | Notes |
| --- | --- | --- | --- |
| RTL8188E / EUS (USB) | [RTL8188EAirport](https://github.com/zexry619/RTL8188EAirport) | ❌ | TP-Link TL-WN725N, native IO80211 |
| RTW89 series | [AirPort_RTW89](https://github.com/FranciumOS-org/AirPort_RTW89) | ❌ | Generic RTW89 kext |
| RTL88xx | [Airport_RTW88](https://github.com/xnoah222/Airport_RTW88) | ❌ | Native AirPort driver |
| RTL8188CU (D-Link DWA-121) | [Panther driver](https://github.com/invartam/driver-dwa121-macx-panther) | ❌ | Older USB Wi-Fi cards |
| RTL8814AU (USB) | [RTL8814Native](https://github.com/DrogaBox/RTL8814Native) | ⚠️ Experimental | macOS 26, software AWDL for AirDrop |
| Generic Realtek (IO80211) | [AirPort-RTW](https://github.com/JoMei9019-real/AirPort-RTW) | ❌ | Native IO80211 driver |
| RTLAirLink (RTL8xxx) | [xnpty](https://github.com/xnpty/RTLAirLink) | ✅ Experimental | First native Realtek AirDrop / AWDL implementation |
| RTL8821CE Bluetooth (Tahoe) | [RealtekBluetoothFirmware](https://github.com/Yangcheng811/RealtekBluetoothFirmware-RTL8821C) | — | 13D3:3558 firmware loader kext |
| Realtek / Intel Bluetooth (Broadcom features)| [BroadTek](https://github.com/FranciumOS-org/BroadTek) | ✅ Experimental | Lilu plugin that spoofs Realtek/Intel BT as Broadcom, AirDrop/Handoff + Apple Watch unlock since 0.3.0, Tahoe 26.7 |

#### Atheros / Qualcomm

| Chip | Driver | Continuity | Notes |
| --- | --- | --- | --- |
| AR946x / AR5Bxx series | [SimpleATH](https://github.com/albertovillaosorno/SimpleATH) | ❌ | PCIe, experimental |
| QCA61x4A (QCA6174A / QCNFA344A) | [Kext Suite](https://github.com/Tangerinne0/hackintosh-qca61x4a-kexts) | ❌ | Full Ath10kMac suite (port of the ath10k Linux driver, 168C:003E), Wi-Fi works inside the Recovery installer, Sonoma 14 / Sequoia 15+ |
| QCA6174A (168c:003e / 0cf3:e007) | [AirportQCA6174](https://github.com/honesty-i-dont-know/QCA6174A-Wireless) | ❌ | Native Wi-Fi + Bluetooth drivers + QCASleepHelper sleep helper, PCIe 168c:003e / Dell 1028:0310, Tahoe 26.7.5 / OC, experimental |
| WCN7850 / FastConnect 7800 | [qwz-macos](https://github.com/f0xeri/qwz-macos) | ❌ | OpenBSD port |
| WCN7850 (WiFi+BT+AirDrop) | [WCN7850-macOS](https://github.com/Marc051297/WCN7850-macOS) | ⚠️ Experimental | AirportWCN7850 + BluetoothWCN7850,Tahoe |
| WCN6855 / FastConnect 6900 (QCNFA765) | [WCN6855-macOS](https://github.com/tianang051-art/WCN6855-macOS) | ✅ Experimental | AirportWCN6855 + BluetoothWCN6855, native awdl0 / Tahoe |

#### Other

| Chip / Project | Link | Notes |
| --- | --- | --- |
| Xiaomi 8265 AWDL fix | [baggioyfan](https://github.com/baggioyfan/xiaomi-mi-air-13.3-2017-airportitlwm-awdl) | Intel 8265 AirportItlwm + AWDL |
| AhCheck | [usernocta](https://github.com/usernocta/AhCheck) | Native Hackintosh diagnosis/repair tool: kext checks |
| awdl-monitor | [Harshshah6](https://github.com/Harshshah6/awdl-monitor) | Monitors awdl0 / AirDrop / Continuity |
| TCC-Access | [RizkiIqbal02](https://github.com/RizkiIqbal02/TCC-Access) | GUI for TCC permissions with AMFI disabled |
| tcc-helper | [GeekAudio](https://github.com/GeekAudio/tcc-helper) | Writes TCC entries by reverse-mapping permissions from Info.plist when AMFI is off (amfi=0x80), bypassing permission prompts |
| fakedAMFI | [awesomenull-dev](https://github.com/awesomenull-dev/fakedAMFI) | Keeps TCC working without AMFI |
| HackintARM | [HackSucks](https://github.com/HackSucks/HackintARM) | ARM64 Hackintosh |
| Armito | [SoulDotPrime](https://github.com/SoulDotPrime/Armito) | Cross-architecture binary translation / firmware interop (target: Apple M3 on x86-64, experimental) |
| ryzenstatus-utils | [DrogaBox](https://github.com/DrogaBox/ryzenstatus-utils) | Menu-bar Ryzen status + Dynamic Island |
| EgisTec 0570 fingerprint capture | [huangjie2023](https://github.com/huangjie2023/egis0570-macos) | EgisTec 1c7a:0570 fingerprint capture tool |
| Goodix 27c6:5125 fingerprint | [brkbrlz16](https://github.com/brkbrlz16/HackintoshFP) [GUI panel](https://github.com/brkbrlz16/HackintoshFPGUI) | Huawei MateBook 16 fingerprint: fppair self-paired PSK + TLS 1.2 session + 80x64 capture (Tahoe); GUI requires hfpd >= 0.13 |
| MXC6655 accelerometer | [maxwell-feng](https://github.com/maxwell-feng/MXC6655) | MXC6655 IOKit driver + automatic screen rotation |
| ACP6x PDM microphone | [Game-5040](https://github.com/Game-5040/acp6x-pdm-macos) | AMD ACP6x digital microphone kext + HAL plugin |
| Sidecar x264 patch | [batqwq](https://github.com/batqwq/hackintosh-sidecar-x264) | libx264 user-space patch for wireless Sidecar |
| s5usbkill | [Game-5040](https://github.com/Game-5040/s5usbkill-macos) | kext fix for USB powering back on after shutdown |
| BtRpaFix | [KSLengYu](https://github.com/KSLengYu/BtRpaFix-kext) | Fixes Apple Watch BLE RPA / PHY on non-Apple Bluetooth |
| Framework 13 Pro docs | [lems-hardware](https://github.com/lems-hardware/lhl-hackintosh-docs) | Framework 13 Pro Hackintosh notes |
| AX210 PCIe all versions | [perez987](https://github.com/perez987/Intel-AX210-on-Sonoma-Sequoia-Tahoe) | No OCLP needed |
| OCLP Broadcom + Intel mix | [kgp-macPro](https://github.com/kgp-macPro/OCLP-CustoMac) | Modern Wi-Fi support |
| Continuity troubleshooting tool | [IAmLegionVaal](https://github.com/IAmLegionVaal/macOS-Bluetooth-AirDrop-and-Continuity-Troubleshooter) | Troubleshooting tool |
| AWDL toggle panel | [Microburo](https://github.com/Microburo/awdl-toggle) | Controls AirDrop latency |
| FeatureUnlock-Tahoe | [kgp-macPro](https://github.com/kgp-macPro/FeatureUnlock-Tahoe) | Unlocks AirPlay screen mirroring (chip-agnostic) |
| OpenKext CLI | [openkext](https://github.com/openkext/cli) | Find/verify/install kexts into OpenCore from the OpenKext catalog |
| ocboot EFI collection | [ocboot](https://github.com/ocboot) | OpenCore EFI configs split by brand/series (ThinkPad X1/T/E/P/W, Lenovo Legion/Tianyi/Zhaoyang/Xiaoxin/YOGA, HP ProBook/EliteBook/ZBook, MSI, Huawei, 40+ series) |
| HackMate | [hackmatelabs](https://github.com/hackmatelabs/hackmate) | Creates a bootable OpenCore Hackintosh USB without hand-editing config.plist |
| OCforge | [kevinisgoated24](https://github.com/kevinisgoated24-spec/OCforge) | CLI + desktop GUI that generates an OpenCore EFI from a description |
| HackicLab | [SLEP-KOMP](https://github.com/SLEP-KOMP/HackicLab) | Builds an OpenCore Hackintosh EFI with a Windows GUI (hardware scan + ocvalidate checks) |
| Hackintosh-for-All-Computers | [yusufklncc](https://github.com/yusufklncc/Hackintosh-for-All-Computers) | macOS images + generic OpenCore EFI collection |
| Hackintosh-Toolkit-CN | [WenQiangStudio](https://github.com/WenQiangStudio/Hackintosh-Toolkit-CN) | Hackintosh toolkit: full guides for office / gaming / all-round laptops and servers (OpCore-Simplify + gibMacOS) |
| OpCore-OneClick | [redpersongpt](https://github.com/redpersongpt/OpCore-OneClick) | One-click OpenCore Hackintosh for compatible laptops/PCs |
| OpCore-Simplify | [lzhoang2801](https://github.com/lzhoang2801/OpCore-Simplify) | Generates an OpenCore EFI from your hardware (★7.9k) |
| OCAuxiliaryTools | [minhnhan-tran](https://github.com/minhnhan-tran/OCAuxiliaryTools) | config.plist editor (Qt) + EFI builder / SIP calculation |
| macos-iso-builder | [LongQT-sea](https://github.com/LongQT-sea/macos-iso-builder) | Bootable macOS installer ISO/DMG straight from Apple via GitHub Actions (★3.4k) |
| Hackintool | [benbaker76](https://github.com/benbaker76/Hackintool) | New home of headkaze/Hackintool, the Swiss army knife of Hackintoshing (★3.6k) |
| OCLP4Hackintosh | [5T33Z0](https://github.com/5T33Z0/OCLP4Hackintosh) | Concise guide to patching Intel Hackintoshes with OCLP |
| HP ProBook / EliteBook Package Creator | [chris1111](https://github.com/chris1111/HP-Probook-EliteBook-Package-Creator
| ThinkStation P360 (RTX 3080) | [dsk320](https://github.com/dsk320/Hackintosh-Research) | Intel desktop macOS + RTX 3080 GPU experiment |-OC) | OC package generator for HP ProBook/EliteBook |
| OC Theme Studio | [huangjinkun2006](https://github.com/huangjinkun2006/oc-theme-studio) | Native macOS OpenCore theme editor (Swift/AppKit, with boot simulation) |
| Champollion | [Sparta11102](https://github.com/Sparta11102/Champollion) | Reverse Rosetta: run ARM64 apps on Intel |
| Stambha | [garvitsurana271](https://github.com/garvitsurana271/stambha) | Run native Apple-silicon macOS on ordinary Intel / AMD machines via translation, with NVIDIA GPU acceleration; ★249 (experimental) |
| cross-metal-to-nvk | [NoahSizemore](https://github.com/NoahSizemore/cross-metal-to-nvk) | CrossOver through the native NVK path (NVIDIA + games) |
| OpenCore_Patch_Build | [wjz304](https://github.com/wjz304/OpenCore_Patch_Build) | OpenCore Mod automated builds |
| HackintoshBar | [AllanLny](https://github.com/AllanLny/HackintoshBar) | Menu bar one-click check/update for WhateverXe and other kexts |
| AMD PMU/SMU monitor | [RuyimgByCN](https://github.com/RuyimgByCN/amd-power-gadget-macos) | Native macOS x86_64 AMD power/clock/thermal + Zen PMU/SMU monitor |
| ZJS5 OpenCore shutdown fix | [ZaydelJmz](https://github.com/ZaydelJmz/ZJS5-OpenCore-Shutdown) | Experimental dual-kext fix for macOS auto-restart after shutdown |
| Kext-Viewer | [maddog860](https://github.com/maddog860/Kext-Viewer) | Lightweight viewer for currently loaded kexts |
| hackintosh-electron-igpu-fix | [whoissava](https://github.com/whoissava/hackintosh-electron-igpu-fix) | Fix Electron apps (Discord/Slack/VSCode) glitching on AMD iGPU: generates launchers with GPU accel off |
| LOQ-Vantage | [xnpty](https://github.com/xnpty/LOQ-Vantage) | Native macOS hardware control center + stutter-free telemetry for Lenovo LOQ / Legion |
| hackintosh-opencore-builder | [fajrisilmi6-prog](https://github.com/fajrisilmi6-prog/hackintosh-opencore-builder) | OpenCore EFI builder Agent Skill: hardware audit + SSDTs + two-stage EFI |
| IntelGate | [kaptenamv](https://github.com/kaptenamv/IntelGate) | Intel Mac installer helper: detects model, recommends macOS versions, creates bootable USB (MIT, free) |
| Corpnewt-Utilities-Downloader2 | [LAbyOne](https://github.com/LAbyOne/Corpnewt-Utilities-Downloader2) | Corpnewt toolchain downloader |
| huawei-battery-macos | [matczaak](https://github.com/matczaak/huawei-battery-macos) | Huawei laptop battery health maintenance |
| hack-touchid | [hackintosh-user](https://github.com/hackintosh-user/hack-touchid) | Hackintosh Touch ID support |
| S0ixStandby | [labrouss](https://github.com/labrouss/S0ixStandby) | kext: fixes modern standby S0ix |
| XHUB-Mapper | [5T33Z0](https://github.com/5T33Z0/XHUB-Mapper) | USB port mapping via ACPI |
| VPXFixUp | [medkintos](https://github.com/medkintos/VPXFixUp) | Lilu plugin for VideoToolbox hardware encoding |
| YT6801 (Motorcomm) | [MiniYv](https://github.com/MiniYv/yt6801-for-macOS) | Motorcomm YT6801 Ethernet DriverKit driver |
| OpCore XHUB Studio | [yankuro025](https://github.com/yankuro025/OpCore-XHUB-Studio) | All-in-one tool: automatic OpenCore EFI generation + XHUB USB port mapping (kext-free) + DSDT analysis + live hardware scan |
| Eric-BlueToolFixup | [Ersiter](https://github.com/Ersiter/Eric-BlueToolFixup) | Intel Bluetooth patch (macOS 14–27): AirDrop discovery / Instant Hotspot / AirPods A2DP + spatial audio; pairs with Eric-AirportItlwm |
| GlassMonitor | [iceunlim](https://github.com/iceunlim/hardware-monitor) | macOS 26 menu bar hardware monitor: Liquid Glass panel, reads sensors without root |
| ASUSControl | [ixboss](https://github.com/ixboss/asus-control-macos) | Native control suite for ASUS ROG / TUF laptops: performance modes + EC fan curves + battery charge limit + backlight; an Armoury Crate replacement |
| AccelVK | [Tesget512](https://github.com/Tesget512/AccelVK) | Pure userspace Vulkan 1.4 driver for AMD GPUs (Mesa RADV + ACO), zero Metal, zero kext |
| SyStats | [Syuhadak27](https://github.com/Syuhadak27/SyStats) | Menu bar power telemetry + battery charge limit (YogaSMC / ThinkVPC) + EFI / ACPI checks |
| yoga-fp (Yoga 920 fingerprint) | [isaacmateosv](https://github.com/isaacmateosv/yoga920-fingerprint-macos) | Synaptics / Validity 06cb:0081 fingerprint: lock screen + sudo + password autofill (Tahoe, full SIP) |
| RidgeKey synatlsmoc (Synaptics 06cb:00d4 fingerprint) | [lppsuixn](https://github.com/lppsuixn/RidgeKey-synatlsmoc-00d4) | Synaptics Tudor Match-In-Sensor 06cb:00d4: ported libfprint synatlsmoc + RidgeKey GUI, lock screen unlock / sudo authorization / password fill (coexists with Windows Hello) |
| Reims-Go | [Nwflower](https://github.com/Nwflower/Reims-Go) | One-click GPU-accelerated macOS VM on Windows (QEMU + reims-vgpu / Vulkan vGPU + WHPX), macOS Tahoe 26; needs a Vulkan discrete GPU (NVIDIA RTX tested so far) + 16 GB RAM + 150 GB free space; ★2.7k (virtualization, not a bare-metal install) |
| SimpleHDA | [laobamac](https://github.com/laobamac/SimpleHDA) | HDA audio driver for macOS Tahoe and later: Lilu → SimpleHDA, built-in AppleALC configuration + VoodooHDA generic backend, automatic HAL detection + localized names for 41 devices |
| OC-Little Translated | [5T33Z0](https://github.com/5T33Z0/OC-Little-Translated) | Chinese translation of the OC-Little ACPI hotpatch samples and guide (OpenCore <= 1.0.9 / macOS <= 26.x) |
| hackintosh-keyboard-fix | [s17765152890-gif](https://github.com/s17765152890-gif/hackintosh-keyboard-fix) | Caps Lock only toggles letter case + tap left Shift to switch between Chinese and English input (verified on macOS 15.8.1 Simplified Pinyin) |
| GenSMBIOS | [corpnewt](https://github.com/corpnewt/GenSMBIOS) | Python script that generates the SMBIOS codes (MLB / ROM / SystemSerialNumber / SystemUUID), based on acidanthera/macserial, essential for building a Hackintosh |
| Continuity Camera capability patch | [Game-5040](https://github.com/Game-5040/continuity-camera-caps) | Enables Continuity Camera on macOS 26 without T2 / Apple Silicon (userspace shim, no kext, does not modify SIP), works over both USB and AWDL |
| GiMATE for macOS | [Luminous418](https://github.com/Luminous418/Gimate-MacOS) | Native control center replacement for Gigabyte GAMING A16 (GA6H): keyboard RGB / fan curves / charge limit / display MUX / sensors, reverse-engineered from GiMATE.dll (WIP) |
| AMDRM | [buyddy](https://github.com/buyddy/AMDRM) | Temporarily hand FairPlay DRM to the AMD dGPU: toggle with `amdrm.sh on/off`, fixes Safari Netflix S7706, no boot-args / kext / SIP disable |
| universal-macos-hidpi | [yuanshuai2017](https://github.com/yuanshuai2017/universal-macos-hidpi) | One-key unlock of the native Retina scale tiles in System Settings, supports WhateverGreen / IntelXeFB (Arc 130V/140V) and multi-display |
| hackintosh-agent-skills | [momochisoundpost](https://github.com/momochisoundpost/hackintosh-agent-skills) | 6 Agent Skills packaging a decade-plus of Hackintosh experience: model matching / EFI mining and cleanup / boot log troubleshooting + Python OpenCore/Clover toolchain |
| HackinMac-Tool | [minhnhan-tran](https://github.com/minhnhan-tran/HackinMac-Tool) | Qt config.plist editor + EFI Builder derived from OCAT |
| RyzenXHCIBootFix | [brkbrlz16](https://github.com/brkbrlz16/RyzenXHCIBootFix) | kext: fixes random boot freezes on AMD Ryzen APUs (hands over the xHCI controllers, no Lilu needed, replaces the now-broken GUX-RyzenXHCIFix) |
| PC711Probe | [hrx114514x](https://github.com/hrx114514x/PC711Probe) | Lilu plugin: fixes IONVMeFamily Identify-timeout panics on SK hynix PC711/BC711/BC511 and Samsung PM991 (does not load when macOS 26 identifies the drive natively) |
| PCM Power Gadget for macOS | [RuyimgByCN](https://github.com/RuyimgByCN/pcm-power-gadget-macos) | Native power / frequency / temperature / performance monitor based on Intel PCM (macOS 12-26) |
| IOAudioHDA | [chris1111](https://github.com/chris1111/IOAudioHDA) | Native HD Audio single kext (injected by the bootloader, not a Lilu plugin, no AppleALC / alcid), macOS 11-27 |
| CirrusAudioFixup | [hoaug-tran](https://github.com/hoaug-tran/CirrusAudioFixup) | Cirrus Logic Smart Amp kext, macOS 14+ |
| SharpScaler | [ConradZn](https://github.com/ConradZn/SharpScaler) | PrismUI V3 native HiDPI & Intel Pipe Scaler studio: 2x HiDPI on any display / SKL-KBL-CFL-ICL hardware scaling / macOS 13-26 |
| RTL8852AU-macOS | [ozzylac](https://github.com/ozzylac/RTL8852AU-macOS) | Realtek RTL8852AU/RTL8832AU USB Wi-Fi kext (ported from linux rtl8852au) + menu bar app, macOS 26 |
| kraken-mac | [zreedeecom](https://github.com/zreedeecom/kraken-mac) | NZXT Kraken Z53/Z63/Z73 AIO liquid cooler fan / pump / LCD control (native Rust service) |
| EM7430 macOS Cellular | [ppphp2218](https://github.com/ppphp2218/em7430-macos-cellular) | Sierra EM7430 4G WWAN userspace cellular driver stack: MBIM/NCM + AT telemetry + SMS |
| AMDRyzenLPMEnabler | [brkbrlz16](https://github.com/brkbrlz16/AMDRyzenLPMEnabler) | kext: makes macOS Low Power Mode actually work on AMD Ryzen (switches EPP) |
| AlienFanSuite | [GeLith](https://github.com/GeLith/AlienFanSuite) | Fan control suite for the whole Dell / Alienware lineup: AlienFan.kext (reads the EC directly via ACPI/WMI WMAX) + FanControl GUI |
| USBInjectAll | [kaoskinkae](https://github.com/kaoskinkae/USBInjectAll) | Tahoe-maintained branch of RehabMan's USBInjectAll (0.7.5 build + CorpNewt patches) |
| YMTC PC41Q DriveKit | [QAQxiaoyu14](https://github.com/QAQxiaoyu14/ymtc-pc41q-drivekit) | Analysis + driver attempt kit for the YMTC PC41Q (1E49:1081) not being recognized in the macOS Recovery screen |
| Mechrevo Toolbox | [Lawrence629](https://github.com/Lawrence629/mechrevo-toolbox) | Native macOS hardware control center for Mechrevo (keyboard / fans / performance modes, modeled on thinkbook-toolbox) |
| Hacki-Forge | [KTApex](https://github.com/KTApex/Hacki-Forge) | Windows OpenCore EFI auto-builder + full native macOS auto-selector + bootable recovery USB creator |
| STAY-hackintosh | [STAy](https://github.com/Everywhere-of-STAy/STAY-hackintosh) | Windows OpenCore EFI generator & manager (WinUI 3 single-file, with .NET 8 / Python runtime) |
| RTL8192EEAirport | [macslopper](https://github.com/macslopper/RTL8192EEAirport) | Realtek RTL8192EE wired NIC native kext (macOS 26 Tahoe) |
| MT7927 / MT6639 drivers | [zzzyy678](https://github.com/zzzyy678/mt7927-macos-driver-kit) | MediaTek MT7927 Wi-Fi 7 + MT6639/MT7925 Bluetooth driver source (x86_64 macOS, Native components plug into the Wi-Fi system) |
| USBPortMapper | [akom1976](https://github.com/akom1976/USBPortMapper) | Native USB port mapping tool for OpenCore Hackintosh (IORegistry live highlighting + paired USB mapping) |
| ryzenpm | [tarikkemalyanik](https://github.com/tarikkemalyanik/ryzenpm) | AMD Ryzen Hackintosh CLI tool: Core Performance Boost + low-power P-state switching (no root required) |
| IrisXeMetal-Driver-macOS | [zep245](https://github.com/zep245/IrisXeMetal-Driver-macOS) | macOS iGPU driver for Tiger Lake Iris Xe (8086:9a49) built from scratch (Metal acceleration + display compositing), macOS 15/16 |
| sidecar-fit-macos | [Game-5040](https://github.com/Game-5040/sidecar-fit-macos) | Sidecar virtual display HiDPI layout keeper for macOS 26 Tahoe + NullMoth (auto-recovers Full Screen / Sidebar / Touch Bar modes) |
| Hackintosh Audio Guide | [kaoskinkae](https://github.com/kaoskinkae/Hackintosh-Audio-Guide) | Side-by-side comparison + install guide for five Intel HDA audio options on macOS Tahoe (Dec 2026) |
| STAY-opencore-tool | [STAy](https://github.com/Everywhere-of-STAy/STAY-opencore-tool) | WinUI 3 OpenCore configuration tool rebuilt from OCAuxiliaryTools (STAY Hackintosh tool series) |
| GarnetRX | [InSnh-Gd](https://github.com/InSnh-Gd/GarnetRX) | AMD RDNA 4 (RX 9000) driver for macOS 26 Tahoe |
| VirtualT2-Synaptics-TouchID | [RumiDaNeko](https://github.com/RumiDaNeko/VirtualT2-Synaptics-TouchID) | Apple T2 reverse engineering and bare-metal emulation prototype (Synaptics TouchID fingerprint) |
| HPECWake | [bangmaple](https://github.com/bangmaple/HPECWake) | HP ProBook 4 G1i EC wake / power button / AC replay kext |
| SMCHPSensors | [bangmaple](https://github.com/bangmaple/SMCHPSensors) | HP ProBook 4 G1i sensors VirtualSMC plugin |
| xnu-nvg | [TheFormidable](https://github.com/TheFormidable/xnu-nvg) | NVIDIA proprietary driver stack running directly on the XNU kernel (RTX 5050 Blackwell, no driver patching) |
| efi-magic-fix | [cmalf](https://github.com/cmalf/efi-magic-fix) | One-click repair of a broken / full EFI partition (macOS built-in tools only) |
| oc-scanpolicy-generator | [cmalf](https://github.com/cmalf/oc-scanpolicy-generator) | Shell script that generates OpenCore ScanPolicy values |
| AMDXHCIPreflight | [Emilelu](https://github.com/Emilelu/amdxhci-preflight) | AMD platform xHCI boot-freeze preflight kext |
| MX350 macOS Driver | [meqinxi-hub](https://github.com/meqinxi-hub/mx350-macos-driver) | MX350 (Pascal GP107) experimental iGPU driver workspace |
| MacButler | [yimaochem](https://github.com/yimaochem/MacButler) | macOS system management and hardware control tool for Hackintosh / Mac |
| Yoga Hub | [isaacmateosv](https://github.com/isaacmateosv/yoga-hub) | Yoga 920 all-in-one menu bar tool: battery care / fingerprint unlock / adaptive brightness / auto-rotate |
| PadGlisse | [ouali-code](https://github.com/ouali-code/amazon-basics-touchpad-macos) | Amazon Basics USB-C wired touchpad macOS driver |
| Mirra | [eiyuumiru](https://github.com/eiyuumiru/Mirra) | Native macOS companion app for iPhone Mirroring |
| WCN6855-macOS | [tianang051-art](https://github.com/tianang051-art/WCN6855-macOS) | Qualcomm WCN6855 Wi-Fi 6 + Bluetooth + AirDrop native driver (Tahoe, no OCLP) |
| RemoteKey | [bangmujer](https://github.com/bangmujer/remotkey-ios) | Turns an iPhone into a Mac mouse and keyboard |
| EFI Theme Manager | [burakceyy](https://github.com/burakceyy/efi-theme-manager) | Manage Clover / OpenCanopy themes from Linux |
| MacInfo | [iTGower](https://github.com/iTGower/MacInfo) | macOS hardware info viewer (arm64 / x86_64) |
| HardwareHub | [Caozl9021](https://github.com/Caozl9021/HardwareHub) | Clevo chassis hardware monitoring and fan thermal kit (ClevoFanProbe.kext + hardwarehubd) |
| Hackintosh EFI Configurator | [SingGin116](https://github.com/SingGin116/HackintoshEFIConfigurator) | Pure-stdlib Python EFI configuration web tool (zero third-party dependencies) |
| QBoot | [qmjy592](https://github.com/qmjy592/QBoot-Hackintosh) | Lightweight standalone boot manager (Intel Mac / x86 compatible) |
| XeGfx-intel-drivers | [rodgod-rr](https://github.com/rodgod-rr/XeGfx-intel-drivers) | Linux i915 driver running inside the macOS kernel, replacing WhateverXe; Metal via Mesa Vulkan (ANV) |
| Ice-Lake-Audio | [ItzKazuki](https://github.com/ItzKazuki/Ice-Lake-Audio) | Infinix INBOOK X2 (Ice Lake-LP) SOF audio driver: internal speakers + 3.5mm headphone / ES8336 codec |
| IntelBTIdle | [brkbrlz16](https://github.com/brkbrlz16/IntelBTIdle) | Intel USB Bluetooth idle suspend Lilu plugin (macOS Monterey-Tahoe), can also idle-suspend USB cameras |
| HuaweiSMC | [brkbrlz16](https://github.com/brkbrlz16/HuaweiSMC) | Huawei MateBook 16 (Ryzen 7 5800H) hardware feature kext: hotkeys / Fn / fan sensors / charging control / power button |
| QCA9377-Monterey | [sahilyadav3616](https://github.com/sahilyadav3616/QCA9377-Monterey) | Qualcomm Atheros QCA9377 Wi-Fi + Bluetooth macOS Monterey 12 experimental kit |
| UniXNU-latitude-7455 | [haol666](https://github.com/haol666/UniXNU-latitude-7455) | Native macOS 27.3 (arm64e) bring-up for Dell Latitude 7455 on Snapdragon X Elite |
| ocvalidate-action | [brokeyourbike](https://github.com/brokeyourbike/ocvalidate-action) | GitHub Action: auto-runs ocvalidate to validate OpenCore config.plist |
| OpCore-XHUB-Studio | [yankuro025](https://github.com/yankuro025/OpCore-XHUB-Studio) | Python cross-platform config.plist editor + EFI builder (macOS / Windows / Linux) |
| Macdows-Switcher | [ShirokoTvT](https://github.com/ShirokoTvT/Macdows-Switcher) | Windows tray + macOS menu bar dual-end boot target selector (OpenCore dual-boot) |
| ForbiddenItlwm-AC8260 | [xSiwy](https://github.com/xSiwy/ForbiddenItlwm-AC8260) [Link](https://github.com/retropineaple/ForbiddenItlwm) | Intel Dual Band Wireless-AC 8260 AWDL bidirectional + Wi-Fi 2.4/5 GHz (hal_iwm) |
| Z890USB4 | [daliansky](https://github.com/daliansky/ASUS-TUF-GAMING-Z890-PLUS-WIFI-Hackintosh) | Z890 Arrow Lake-S native Thunderbolt 4 / USB4 kext: 40 Gb/s dual-lane, PCIe tunneling, native System Information reporting (SPThunderboltDataType) |
| OpenUSB4 | [yuanshuai2017](https://github.com/yuanshuai2017/OpenUSB4) | Native Intel iGPU USB4 / TB4 driver (SW CM kext, Tiger Lake – Core Ultra Series 2/3, verified on Lunar Lake Tahoe 26.7.3) |
| VCPHWUnlock | [GaryOAO](https://github.com/GaryOAO/VCPHWUnlock) | Lilu plugin: unlock local HEVC hardware encoding on T2-less MacPro7,1 / iMacPro1,1 + AMD Navi (Sidecar / AirPlay) |
| OpenCore_NO_ACPI_Build | [wjz304](https://github.com/wjz304/OpenCore_NO_ACPI_Build) | OpenCore Mod auto build (star 107) |
| MHelper | [FranciumOS-org](https://github.com/FranciumOS-org/MHelper) | GHelper for macOS: ASUS laptop performance modes / fans / battery charge limit / RGB backlight (menu-bar app, works with AsusSMC) |
| TheHackintosher | [akom1976](https://github.com/akom1976/TheHackintosher) | Native macOS diagnostics app: Intel/AMD Hackintosh seven-module hardware scan + fix suggestions |
| hackperfect | [riftaway7-code](https://github.com/riftaway7-code/hackperfect) | Terminal diagnostic tool: auto-scans drivers / USB ports / OC config / graphics / battery & sleep, fixes USB ports hidden by firmware and low power mode |
| oneclickmac | [nathanaellbc](https://github.com/nathanaellbc/oneclickmac) | One-click macOS installer on Windows: hardware check / download system / write OpenCore USB stick |
| Nullmoth-Liberator-Manual-Install | [Litemint09](https://github.com/Litemint09/Nullmoth-Liberator-Manual-Install) | NullMoth Golden Gate manual install script |
| AirportMarvell | [Xiufeng-dev](https://github.com/Xiufeng-dev/AirportMarvell) | Native Wi-Fi driver for Marvell AVASTAR 88W8897: tested on Surface Pro 4, per-version builds for macOS 12-26 (PCIe 11ab:2b38) |
| Windows Hello support | [SukrutMannari](https://github.com/SukrutMannari/Hackintosh-Windows-Hello-Support) | Reworked Glance V2 + USB IR sensor detection, IR face unlock (pam_face) / macOS 15+ |
| SmoothBacklight | [alessandroamodei90-code](https://github.com/alessandroamodei90-code/SmoothBacklight) | Lilu plugin: smooth backlight brightness transitions, loads only on the Tahoe (25G429) kernel, pairs with WhateverXe |
| GXFP5130-macOS | [alessandroamodei90-code](https://github.com/alessandroamodei90-code/GXFP5130-macOS) | Huawei MateBook D16 2024 power-button Goodix GXFP5130 fingerprint: EC mailbox kext + SSDT + PAM, sudo / lock screen unlock (not Touch ID) |
| penbridge | [nerdjb](https://github.com/nerdjb/penbridge) | Wacom I2C touchscreen pressure / tilt fix (056A:5215), fills in VoodooI2C HID descriptor dispatch |
| BlueToolFixupAPFSVerifyFixup | [zjr-attention](https://github.com/zjr-attention/BlueToolFixupAPFSVerifyFixup) | Lilu plugin: fixes code signing / APFS verification failures caused by BlueToolFixup memory patches, Sonoma-Tahoe x86_64 |
| WakeKeyPressFix | [brkbrlz16](https://github.com/brkbrlz16/HackintoshWakeKeyPressFix) | Fixes stuck DarkWake: turns the screen back on after wake, tested on Tahoe 26.7.1 (MateBook 16 / 5800H) |
| X1EControlBar | [iicto](https://github.com/iicto/Lenovo-Yoga-Slim-7x-X1EControlBar) | Yoga Slim 7x (X1E-78-100) menu bar control center: PMIC charge limit / thermal control / PLD curves / quad-speaker effects / AI noise-cancelling mic |
| X1EAudio-MicNS | [iicto](https://github.com/iicto/X1EAudio-MicNS) | Yoga Slim 7x quad-speaker DSP V2.1 + RNNoise AI noise-cancelling mic HAL driver (macOS 27.3) |
| HP-Monitor | [bangmaple](https://github.com/bangmaple/HP-Monitor-macOS) | HP ProBook 4 G1i (Arrow Lake / Arc 140T) menu bar monitor: CPU/GPU/power/temperature/fan + HP 5MP HD virtual camera |
| D-LinkUtility-Package | [chris1111](https://github.com/chris1111/D-LinkUtility-Package) ★92 | MediaTek/Ralink USB Wi-Fi adapter driver package (MT7601/MT7610/RT5370/RT2870 etc.), macOS Catalina 10.15 – Tahoe 26, includes Wifi-Utility management tool |
| WirelessAdapterCloverBigSur | [chris1111](https://github.com/chris1111/WirelessAdapterCloverBigSur) ★60 | Realtek 802.11n/ac USB Wi-Fi adapter driver package, macOS Big Sur 11 – Tahoe 26, includes management tool |
| WiFi-Mode-Switcher | [ammarsi274](https://github.com/ammarsi274/WiFi-Mode-Switcher) | Intel Wi-Fi itlwm / ForbiddenItlwm one-click switcher (script + double-click app) |
| Mechrevo Toolbox (Baichun-Song) | [Baichun-Song](https://github.com/Baichun-Song/mechrevo-toolbox) | Mechrevo native macOS hardware control center (keyboard / fan / performance mode / battery care / water cooling), MechrevoEC.kext zero-dependency, macOS 13–26 |
| hackbook | [aalmamunsikder](https://github.com/aalmamunsikder/hackbook) ★29 | GUI tool: detect hardware, generate OpenCore files, create macOS installer USB; supports macOS 10.13–26, Linux/Windows/macOS; early experimental |
| s0ix-sleep-macos | [Game-5040](https://github.com/Game-5040/s0ix-sleep-macos) | S0ix/Deep Idle sleep solution for AMD Fire Range + NVIDIA Blackwell without S3 (SleepHalt.kext + SSDT-LPS0 + s0ix-agent), tested on Tahoe 26.7.3 |
| Isengard LCD | [IgorBressan](https://github.com/IgorBressan/Super-frame-isengard-lcd) | Control for the SuperFrame Isengard Magic 2.1-inch round LCD on the water cooler (GIF / brightness / clock), replaces the Windows-only SmartMonitorX28 |

#### Buying advice

| Need | Recommended |
| --- | --- |
| Full iMessage / AirDrop / Handoff / AirPlay | **BCM94360Z4** (PCIe to M.2) |
| Fits an M.2 slot directly | **Intel AX200/AX201** (AirportItlwm) |
| Laptop M.2 slot | **MediaTek MT7921/MT7922** or **Intel AX210/AX211** |
| USB external (temporary) | **Realtek RTL8188E** / **RTL8188CU** |
| Older laptops | **Intel 8265/8260** (AirportItlwm) |
| Desktop without an M.2 slot | **BCM94360Z4 PCIe card** or **Intel AX210S PCIe adapter** |

| Model         | Repository                                                                         | Guide                                                                                        | Notes                                                       |
| ---------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| **Hardware compatibility list** | [Link](https://github.com/CrazyPegAsus/macOS-Mojave-Compatibility-hardware-list) |                                                                                                 | Thanks: [CrazyPegAsus](https://github.com/CrazyPegAsus)      |
| Hackintosh buyers guide   | [Link](https://github.com/khronokernel/Anti-Hackintosh-Buyers-Guide)             |                                                                                                 | Hackintosh Buyers Guide                                    |
| Hackintosh Installer University   | [Link](https://github.com/huangyz0918/Hackintosh-Installer-University)           | [Link](https://github.com/huangyz0918/Hackintosh-Installer-University/blob/master/README-CN.md) | Similar scope to this repo; the author opened it up, so we list it as a supplement |
| Hackintosh mutual-aid project   |                                                                                  |                                                                                                 | Similar to this repo                                             |




## Submit other models [here](https://github.com/daliansky/Hackintosh)

## Acknowledgements

- macOS by [Apple](https://www.apple.com/)
- Projects maintained by [RehabMan](https://github.com/rehabman): [OS-X-Clover-Laptop-Config](https://github.com/RehabMan/OS-X-Clover-Laptop-Config) [Laptop-DSDT-Patch](https://github.com/RehabMan/Laptop-DSDT-Patch) [OS-X-USB-Inject-All](https://github.com/RehabMan/OS-X-USB-Inject-All) and more
- Projects maintained by [Acidanthera](https://github.com/acidanthera): [OpenCorePkg](https://github.com/acidanthera/OpenCorePkg) [lilu](https://github.com/acidanthera/Lilu) [AirportBrcmFixup](https://github.com/acidanthera/AirportBrcmFixup) [WhateverGreen](https://github.com/acidanthera/WhateverGreen) [VirtualSMC](https://github.com/acidanthera/VirtualSMC) [AppleALC](https://github.com/acidanthera/AppleALC) [BrcmPatchRAM](https://github.com/acidanthera/BrcmPatchRAM) [MaciASL](https://github.com/acidanthera/MaciASL) and more
- Tools by [headkaze](https://www.insanelymac.com/forum/profile/1364628-headkaze/): [hackintool](https://github.com/headkaze/Hackintool) [PinConfigurator](https://github.com/headkaze/PinConfigurator) [BrcmPatchRAM](https://www.insanelymac.com/forum/topic/339175-brcmpatchram2-for-1015-catalina-broadcom-bluetooth-firmware-upload/)
- Projects maintained by [CloverHackyColor](https://github.com/CloverHackyColor): [CloverBootloader](https://github.com/CloverHackyColor/CloverBootloader) [CloverThemes](https://github.com/CloverHackyColor/CloverThemes)
- Projects maintained by [ic005k](https://github.com/ic005k/): [OpenCore Auxiliary Tools OpenCore Configurator OCAT](https://github.com/ic005k/QtOpenCoreConfig)
- Curated by Xianwu: [P-little](https://github.com/daliansky/P-little) [OC-little](https://github.com/daliansky/OC-little)
- Projects maintained by [chris1111](https://github.com/chris1111): [VoodooHDA](https://github.com/chris1111/VoodooHDA-2.9.2-Clover-V15) [Wireless USB Adapter Clover](https://github.com/chris1111/Wireless-USB-Adapter-Clover)
- [itlwm](https://github.com/zxystd/itlwm) and [IntelBluetoothFirmware](https://github.com/zxystd/IntelBluetoothFirmware) by [zxystd](https://github.com/zxystd)
- Tools by [lihaoyun6](https://github.com/lihaoyun6): [CPU-S](https://github.com/lihaoyun6/CPU-S) [macOS-Displays-icon](https://github.com/lihaoyun6/macOS-Displays-icon) [SidecarPatcher](https://github.com/lihaoyun6/SidecarPatcher)
- Tool by [xzhih](https://github.com/xzhih): [one-key-hidpi](https://github.com/xzhih/one-key-hidpi)
- [OpenCore in depth](https://blog.daliansky.net/OpenCore-BootLoader.html), updated by [Bat.bat](https://github.com/williambj1)
- [OpenCore 0.5+ device patches](https://blog.cloudops.ml/ocbook/) [Common-patches-for-hackintosh](https://github.com/athlonreg/Common-patches-for-hackintosh), updated by [athlonreg](https://github.com/athlonreg)
- [XiaoMi NoteBook Pro Hackintosh](https://github.com/daliansky/XiaoMi-Pro-Hackintosh) and [one-key-cpufriend](https://github.com/stevezhengshiqi/one-key-cpufriend), updated by [stevezhengshiqi](https://github.com/stevezhengshiqi)
- Per-platform config files curated by [Miracle-Sakuno](https://github.com/Miracle-Sakuno)
- [github.com](github.com)
- [Gitee](gitee.io)
- [Coding.net](coding.net)

## References

- https://deviwiki.com/wiki/Dell
- https://deviwiki.com/wiki/Dell_Wireless_1820A_ (DW1820A)
- Broadcom 4350 registry, updated by [Hervé](<[https://osxlatitude.com/profile/4953-herv%C3%A9/](https://osxlatitude.com/profile/4953-hervé/)>): https://osxlatitude.com/forums/topic/12169-bcm4350-cards-registry-of-cardslaptops-interop/
- DW1820A supported-model list, updated by [Hervé](<[https://osxlatitude.com/profile/4953-herv%C3%A9/](https://osxlatitude.com/profile/4953-hervé/)>): https://osxlatitude.com/forums/topic/11322-broadcom-bcm4350-cards-under-high-sierramojave/
- Bluetooth driver by [nickhx](https://osxlatitude.com/profile/129953-nickhx/): https://osxlatitude.com/forums/topic/11540-dw1820a-for-7490-help/?do=findComment&comment=92833
- [xjn819](https://blog.xjn819.com/): [Booting Hackintosh with OpenCore](https://blog.xjn819.com/?p=543) [Using AptioMemoryFix.efi correctly on 300-series boards (rewrite)](https://blog.xjn819.com/?p=317)
- [insanelymac.com](https://www.insanelymac.com/)
- [tonymacx86.com](https://www.tonymacx86.com/)
- [pcbeta forum](http://bbs.pcbeta.com)
- [applelife.ru](https://applelife.ru/)
- [olarila.com](https://www.olarila.com/)
- [Hackintoshlifeit](https://github.com/Hackintoshlifeit)

## QQ groups

553283949 [daliansky Hackintosh tech group 6](https://qm.qq.com/cgi-bin/qm/qr?k=kr_hZc5pKK4TCDRaFPwRlfAiB4528InP&jump_from=webapi) 2000 members

630724380 [daliansky Hackintosh tech group 7](https://qm.qq.com/cgi-bin/qm/qr?k=JyGkfKK7U3Xq3TDtpqKOTq_gW7SBg4Uh&jump_from=webapi) 2000 members

713810838 [daliansky Hackintosh tech group 8](https://qm.qq.com/cgi-bin/qm/qr?k=e8E-1Ge2lCoBSTlj8Y4zMxX7l7-V63Iv&jump_from=webapi) 2000 members

688324116 [Hackintosh together](https://qm.qq.com/cgi-bin/qm/qr?k=Fp4HZ5e8A61oCu0GMS5YUqP6COc43-AO&jump_from=webapi) 2000 members

331686786 [Apple together](https://qm.qq.com/cgi-bin/qm/qr?k=No8zvDfvDicT-GfSApw1RMBI-3MQ7zM3&jump_from=webapi) 2000 members

257995340 [Hackintosh together](https://qm.qq.com/cgi-bin/qm/qr?k=acztqL9efoqAOoptc_3moZ9b3Sgczu9_&jump_from=webapi) 2000 members pcbeta registered

875482673 [daliansky Hackintosh tech group](https://qm.qq.com/cgi-bin/qm/qr?k=aZNyoRum_er2mruqmnbX_93ncHNgsyak&jump_from=webapi) 2000 members full

1058822256 [daliansky Hackintosh tech group 2](https://qm.qq.com/cgi-bin/qm/qr?k=1sIT0BDaejgr9t1Hlw16cMnw_Z96zleV&jump_from=webapi) 2000 members full

819662911 [daliansky Hackintosh tech group 3](https://qm.qq.com/cgi-bin/qm/qr?k=aJx9xO7vAmyslCuOdK0bRMmDLpvOCeRw&jump_from=webapi) 2000 members

954098809 [daliansky Hackintosh tech group 4](https://qm.qq.com/cgi-bin/qm/qr?k=iu042k0X5snr--dzAxOzcsvD9Zft9yx7&jump_from=webapi) 2000 members

1161377948 [daliansky Hackintosh tech group 5](https://qm.qq.com/cgi-bin/qm/qr?k=kBV9vCnz-NqtXXJiwnUhaLyJN1D7G0n6&jump_from=webapi) 2000 members

701278330 [Hackintosh Wi-Fi card group](https://qm.qq.com/cgi-bin/qm/qr?k=x57TlUmxz88oXGDWjMOOsWokYi8klE11&jump_from=webapi) 1000 members DW1820A tech support group

891434070 [Catalina Hackintosh group](https://qm.qq.com/cgi-bin/qm/qr?k=TUAxSUUtw_T1N62V0kF1sWvMcDr_eoxc&jump_from=webapi) 2000 members pcbeta registered

939122730 [Catalina Hackintosh group II](https://qm.qq.com/cgi-bin/qm/qr?k=g_rpf7m0LJllE6WHY9c0gVvCTBm1MtuN&jump_from=webapi) 2000 members

891677227 [daliansky advanced group](https://qm.qq.com/cgi-bin/qm/qr?k=xsuIOzF7RXYaRTTbJ5o_UjzohRDUx5UY&jump_from=webapi) 2000 members

943307869 [daliansky advanced group II](https://qm.qq.com/cgi-bin/qm/qr?k=aoSvqrbysdjPo0Wa_XvvPuMG9NMEtOie&jump_from=webapi) 2000 members

275356796 [Morefine Hackintosh group](https://qm.qq.com/cgi-bin/qm/qr?k=H7hFwiVkZq71L7se6rz3hE9QcacqL-dV&jump_from=webapi) 500 members dedicated models only

869792897 [Minisforum U820 Hackintosh group](https://qm.qq.com/cgi-bin/qm/qr?k=TdIS59sEdBCjbz8NbdrQ2IyPG6bMza3_&jump_from=webapi) 500 members dedicated models only

942112153 [Tianyi 510S Mini Hackintosh group](https://qm.qq.com/cgi-bin/qm/qr?k=N5cjw5ksrnmk-RMQ4fPCOo5D_Dxiu47B&jump_from=webapi) 1000 members dedicated models only

673294583 [Xiaoxin Pro Hackintosh tech group](https://qm.qq.com/cgi-bin/qm/qr?k=GgcMJM5-98yB-fc6zyGcTI3OuesrSBRk&jump_from=webapi) 2000 members dedicated models only

946132482 [Xiaoxin Pro Hackintosh](https://qm.qq.com/cgi-bin/qm/qr?k=r-m99xC-BPIRdVkEjU6duvqXMJ-1FOwA&jump_from=webapi) 500 members dedicated models only

943181023 [Lenovo Xiaoxin Air Hackintosh group](https://qm.qq.com/cgi-bin/qm/qr?k=OGO_GSX9ZhtbQ_HNns57Vdxm5pR1wH6V&jump_from=webapi) 500 members dedicated models only

247451054 [Xiaomi PRO Hackintosh advanced group](https://qm.qq.com/cgi-bin/qm/qr?k=mnawqS-p0Djpx-B1sgjJPtMfUtVpn-2-&jump_from=webapi) 2000 members, Xiaomi models only


## Telegram groups

daliansky's blog [http://t.me/daliansky](https://t.me/daliansky)
daliansky's blog # install questions [https://t.me/macos_installer](https://t.me/macos_installer)

Other recommendations:
Install and post-install support group [https://t.me/HackintoshLife_it](https://t.me/HackintoshLife_it)

## Scan the WeChat QR code to follow daliansky's blog

![WeChat](https://blog.daliansky.net/uploads/WeChatandShop.png)

## Donate

If you find this useful, please support future updates with a donation

| paypal                                                                                                                             | WeChat                                                                                        | Alipay                                                                                 |
| ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| [![paypal_daliansky](https://images.daliansky.net/DalianSky/blog/paypal_daliansky.png)](https://www.paypal.me/daliansky) | ![wechatpay_160](https://images.daliansky.net/DalianSky/blog/wechatpay_160.jpg) | ![alipay_160](https://images.daliansky.net/DalianSky/blog/alipay_160.jpg) |

## Star growth

[![Stargazers over time](https://api.star-history.com/svg?repos=daliansky/Hackintosh&type=Date)](https://star-history.com/#daliansky/Hackintosh&Date)

[![img](https://img.shields.io/github/stars/daliansky/Hackintosh.svg?color=ff69b4&label=%E7%82%B9%E8%B5%9E&logoColor=ff69b4&style=social)](https://github.com/daliansky/Hackintosh) [![img](https://img.shields.io/github/followers/daliansky.svg?label=%E7%B2%89%E4%B8%9D&logoColor=success&style=social)](https://github.com/daliansky/Hackintosh) ![img](https://img.shields.io/github/contributors/daliansky/Hackintosh.svg?color=red&label=%E8%B4%A1%E7%8C%AE%E4%BA%BA%E6%95%B0) [![img](https://img.shields.io/github/last-commit/daliansky/Hackintosh.svg?color=orange&label=%E6%9C%80%E8%BF%91%E6%8F%90%E4%BA%A4)](https://github.com/daliansky/Hackintosh)

[![Powered by 100milionseek](https://100milionseek.top/badge.svg)](https://100milionseek.top/)
