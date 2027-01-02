#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
readme_en_dict.py — README_en.md 生成词典（加载器）

实际译文放在同目录的 readme_en_map.tsv 里，一行一条：
    <中文原文>\t<英文译文>

生成流程见 Tools/gen_readme_en.py。补词条只需要往 TSV 里加一行，
不必改这个文件。TSV 按原文长度倒序加载，长句优先匹配。
"""

from pathlib import Path

import re

MAP_FILE = Path(__file__).resolve().parent / "readme_en_map.tsv"

# 正则模板：处理带变量的句式（更新日志前缀、日期、"网卡推荐："等）
RULES = [
    (r"^- 新增机型（笔记本，第二批）：", "- New laptop models (second batch): "),
    (r"^- 新增机型（笔记本）：", "- New laptop models: "),
    (r"^- 新增分类（ARM / Android 平板）：", "- New category (ARM / Android Tablet): "),
    (r"^- 新增机型（第二批）：", "- New models (second batch): "),
    (r"^- 新增机型：", "- New models: "),
    (r"^- 新增台式机（第二批）：", "- New desktops (second batch): "),
    (r"^- 新增台式机：", "- New desktops: "),
    (r"^- 新增驱动 & 工具（第二批）：", "- New drivers & tools (second batch): "),
    (r"^- 新增驱动 & 工具：", "- New drivers & tools: "),
    (r"^- 补充链接：", "- Added links: "),
    (r"^- 修正链接：", "- Fixed links: "),
    (r"<summary>更新日志</summary>", "<summary>Changelog</summary>"),
    (r"^感谢[：:]\s*", "Thanks: "),
    (r"^鸣谢[：:]\s*", "Credits: "),
    (r"^引用自[：:]\s*", "Quoted from "),
    (r"^网卡推荐[：:]\s*", "Recommended Wi-Fi card: "),
    (r"^准系统型号[：:]\s*", "Barebone: "),
    (r"^支持型号[：:]\s*", "Supported models: "),
    (r"^链接\s*(\d)\s*和\s*链接\s*(\d)\s*支持", r"Links \1 and \2 support "),
    (r"^链接\s*(\d)\s*支持", r"Link \1 supports "),
    (r"^链接\s*(\d)\s*[：:]\s*", r"Link \1: "),
    (r"^链接\s*(\d)\s*为\s*", r"Link \1 is "),
    (r"^链接\s*(\d)\s*=\s*", r"Link \1 = "),
    (r"^据说适用于", "Reportedly works with "),
    (r"^也适用于", "Also works with "),
    (r"^适用于", "Works with "),
    (r"^基于", "Based on "),
    (r"^最高支持", "Up to "),
    (r"^可能也支持", "May also work with "),
    (r"^可支持", "Supports "),
    (r"^包含", "Includes "),
    (r"^(\d+) 人群$", r"\1 members"),
    (r"^(\d+) 人 群$", r"\1 members"),
    (r"^(\d+) 人群 ", r"\1 members "),
    (r"^(\d+) 代", r"\1th gen"),
    (r"^(\d+) 寸", r'\1"'),
    (r"^(\d+) 系", r"\1 series"),
    # 表格里反复出现的固定句式（任意位置，不只是行首）
    (r"<br\s*/?>\s*网卡推荐[：:]\s*", "<br />Recommended Wi-Fi card: "),
    (r"网卡推荐[：:]\s*", "Recommended Wi-Fi card: "),
    (r"(\d+)\s*人\s*群", r"\1 members"),
    (r"(\d+)\s*人群", r"\1 members"),
    (r"，限小米机型", ", Xiaomi models only"),
    (r"远景报备群", "pcbeta registered"),
    (r"已满员", "full"),
    (r"非专用机型请勿加入", "dedicated models only"),
    (r"链接\s*(\d)\s*支持", r"Link \1 supports "),
    (r"链接\s*(\d)\s*[：:]\s*", r"Link \1: "),
    (r"链接\s*(\d)\s*[=为]\s*", r"Link \1 = "),
    (r"链接\s*(\d)", r"Link \1"),
    (r"系统[：:]\s*", "OS: "),
    (r"芯片組", "chipset"),
    (r"，", ", "),
    (r"、", ", "),
    (r"（", " ("),
    (r"）", ")"),
    (r"：", ": "),
    (r"；", "; "),
]


# 链接文字：README 里 2100 次 [链接](url) 全靠这张表，翻译一次全站生效
LINKS = {
    "链接": "Link",
    "教程": "Guide",
    "更新日志": "Changelog",
    "远景 pcbeta.com": "pcbeta.com",
    "远景论坛": "pcbeta forum",
    "这里": "here",
    "码云 gitee.io": "Gitee",
    "扣钉 coding.net": "Coding.net",
    "39 军小兵张": "39 jun xiaobing zhang",
    "链接(CLOVER)": "Link (Clover)",
    "链接(OC)": "Link (OC)",
    "clover版链接": "Clover link",
    "oc版链接": "OC link",
    "1链接": "Link 1",
    "OC 1.0.8 版": "OC 1.0.8 Edition",
    "Eric 分支": "Eric fork",
    "GUI 面板": "GUI panel",
    "Panther 驱动": "Panther driver",
    "AirportItlwm Tahoe 分支": "AirportItlwm Tahoe branch",
    "精解 OpenCore": "OpenCore in depth",
    "OpenCore 0.5+ 部件补丁": "OpenCore 0.5+ device patches",
    "使用 OpenCore 引导黑苹果": "Booting Hackintosh with OpenCore",
    "300 系列主板正确使用 AptioMemoryFix.efi 的姿势(重写版）":
        "Using AptioMemoryFix.efi correctly on 300-series boards (rewrite)",
    # 群名
    "一起黑苹果": "Hackintosh together",
    "一起吃苹果": "Apple together",
    "一起啃苹果": "Hackintosh together",
    "黑苹果无线网卡交流群": "Hackintosh Wi-Fi card group",
    "黑苹果交流群": "Hackintosh group",
    "Catalina 黑苹果交流群": "Catalina Hackintosh group",
    "Catalina 黑苹果交流 II 群": "Catalina Hackintosh group II",
    "黑果小兵高级群 II": "daliansky advanced group II",
    "黑果小兵高级群": "daliansky advanced group",
    "morefine 黑苹果交流群": "Morefine Hackintosh group",
    "minisforum U820黑苹果交流群": "Minisforum U820 Hackintosh group",
    "天逸 510s Mini 黑苹果交流群": "Tianyi 510S Mini Hackintosh group",
    "小新 Pro 黑苹果技术群": "Xiaoxin Pro Hackintosh tech group",
    "小新 Pro 黑苹果": "Xiaoxin Pro Hackintosh",
    "联想小新 Air 黑苹果交流群": "Lenovo Xiaoxin Air Hackintosh group",
    "小米 PRO 黑苹果高级群": "Xiaomi PRO Hackintosh advanced group",
    "黑果小兵黑苹果技术群": "daliansky Hackintosh tech group",
    "黑果小兵黑苹果技术群 2": "daliansky Hackintosh tech group 2",
    "黑果小兵黑苹果技术群 3": "daliansky Hackintosh tech group 3",
    "黑果小兵黑苹果技术群 4": "daliansky Hackintosh tech group 4",
    "黑果小兵黑苹果技术群 5": "daliansky Hackintosh tech group 5",
    "黑果小兵黑苹果技术群 6": "daliansky Hackintosh tech group 6",
    "黑果小兵黑苹果技术群 7": "daliansky Hackintosh tech group 7",
    "黑果小兵黑苹果技术群 8": "daliansky Hackintosh tech group 8",
}


MONTHS = ["", "January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]


def _localize_dates(text: str) -> str:
    """2026年12月6日 -> December 6, 2026；12月5日 更新 -> December 5 update；1月1日 更新 -> January 1 update。"""
    def full(m):
        y, mo, d = m.group(1), int(m.group(2)), m.group(3)
        return "Last updated: %s %s, %s" % (MONTHS[mo], d, y)

    def part(m):
        return "%s %s update" % (MONTHS[int(m.group(1))], m.group(2))

    text = re.sub(r"^更新日期：(\d+)年(\d+)月(\d+)日$", full, text)
    return re.sub(r"^- 以下为 (\d+)月(\d+)日 更新$", lambda m: "- " + part(m), text)


def _load() -> dict:
    table = {}
    if not MAP_FILE.exists():
        return table
    for raw in MAP_FILE.read_text(encoding="utf-8").split("\n"):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if "\t" not in raw:
            continue
        zh, en = raw.split("\t", 1)
        table[zh.strip()] = en
    return table


# 精确匹配表：中文原文 -> 英文（覆盖单元格、标题、正文行）
TEXT = _load()

# 常用词兜底：只在整串没有命中时按词替换，用来处理新机型名里的品牌
WORDS = [
    ("机械革命", "Mechrevo"),
    ("未来人类", "Terrans Force"),
    ("玩家国度", "ROG"),
    ("华硕", "ASUS"),
    ("宏碁", "Acer"),
    ("微星", "MSI"),
    ("技嘉", "Gigabyte"),
    ("华擎", "ASRock"),
    ("铭瑄", "Maxsun"),
    ("精粤", "Jingyue"),
    ("华南", "Huanan"),
    ("同方", "Tongfang"),
    ("蓝天", "Clevo"),
    ("蓝宝石", "Sapphire"),
    ("七彩虹", "Colorful"),
    ("麦本本", "Maibenben"),
    ("雷神", "ThundeRobot"),
    ("炫龙", "Shinelon"),
    ("神舟", "Hasee"),
    ("战神", "Hasee"),
    ("联想", "Lenovo"),
    ("小新", "Xiaoxin"),
    ("天逸", "Tianyi"),
    ("昭阳", "Zhaoyang"),
    ("启天", "Qitian"),
    ("拯救者", "Legion"),
    ("荣耀", "Honor"),
    ("小米", "Xiaomi"),
    ("红米", "Redmi"),
    ("华为", "Huawei"),
    ("惠普", "HP"),
    ("戴尔", "Dell"),
    ("松下", "Panasonic"),
    ("富士通", "Fujitsu"),
    ("海尔", "Haier"),
    ("壹号本", "One-Netbook"),
    ("机械师", "Machenike"),
    ("火影", "Hasee"),
    ("精盾", "Hasee"),
    ("三星", "Samsung"),
    ("外星人", "Alienware"),
    ("暗影精灵", "OMEN"),
    ("光影精灵", "Pavilion Gaming"),
    ("暗影骑士", "Nitro"),
    ("飞行堡垒", "TUF Gaming"),
    ("灵耀", "ZenBook"),
    ("无畏", "Vivobook"),
    ("无界", "Wujie"),
    ("星耀", "Xingyao"),
    ("小主机", "mini PC"),
    ("迷你主机", "mini PC"),
]
