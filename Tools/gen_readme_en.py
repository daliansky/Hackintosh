#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_readme_en.py — 由 README.md 生成 README_en.md（英文版）

用法:
    python3 Tools/gen_readme_en.py            # 生成 / 更新 README_en.md
    python3 Tools/gen_readme_en.py --check    # 只报告未翻译条目

翻译来源:
    Tools/readme_en_map.tsv   中文原文<TAB>英文译文，一行一条
    Tools/readme_en_dict.py   RULES(正则模板) + TEXT(读 TSV) + WORDS(品牌兜底)

未命中的文本会原样保留中文，并在 --check 下报告，补 TSV 即可。
Markdown 结构（表格列数、链接、锚点）原样保留，只替换可见文本。
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from readme_en_dict import LINKS, RULES, TEXT, WORDS, _localize_dates  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
README = REPO_ROOT / "README.md"
README_EN = REPO_ROOT / "README_en.md"

CJK = re.compile(r"[\u4e00-\u9fff]")

# 全角标点 -> 半角。中文的 括号/冒号 在英文版里应写成 ASCII。
PUNCT = str.maketrans({
    "（": "(", "）": ")", "：": ":", "，": ",", "、": ",", "；": ";",
    "！": "!", "？": "?", "【": "[", "】": "]", "「": '"', "」": '"',
})

# 长词优先，避免 "无双界" 被 "无界" 先吃掉
_WORDS = sorted(WORDS, key=lambda kv: -len(kv[0]))


def apply_rules(text: str) -> str:
    text = _localize_dates(text)
    for pattern, repl in RULES:
        text = re.sub(pattern, repl, text)
    return text


def apply_words(text: str) -> str:
    for zh, en in _WORDS:
        text = text.replace(zh, en)
    # 品牌重复："Gigabyte 技嘉" -> "Gigabyte Gigabyte" -> "Gigabyte"
    return re.sub(r"\b(\w+)(?: \1\b)+", r"\1", text)


def translate_links(text: str) -> str:
    """把 [中文文字](url) 的文字部分查 LINKS 表，链接本身不动。"""
    def take(m):
        label = m.group(1)
        return "[%s](%s)" % (LINKS.get(label.strip(), label), m.group(2))

    return re.sub(r"\[([^\]]*)\]\(([^)]*)\)", take, text)


def skeleton(text: str) -> tuple[str, list]:
    """把 [文字](链接) 抽成 {L0} 占位符，返回骨架与链接列表。"""
    links = []

    def take(m):
        links.append(m.group(0))
        return "{%d}" % (len(links) - 1)

    return re.sub(r"\[[^\]]*\]\([^)]*\)", take, text), links


def unskeleton(text: str, links: list) -> str:
    return re.sub(r"\{(\d+)\}", lambda m: links[int(m.group(1))], text)


def tr(text: str, missing: list, kind: str) -> str:
    """链接文字 -> 整串查表 -> 骨架查表 -> 正则 -> 品牌兜底；仍含中文则记录。"""
    stripped = text.strip()
    if not CJK.search(stripped):
        return text

    out = None
    # 先翻译 [文字](url) 里的文字，很多单元格只剩链接，这一步就够了
    linked = translate_links(stripped)
    if not CJK.search(linked):
        out = linked
    elif stripped in TEXT:
        out = TEXT[stripped]
    elif linked in TEXT:
        out = translate_links(TEXT[stripped])
    else:
        skel, links = skeleton(linked)
        if links and skel in TEXT:
            out = unskeleton(TEXT[skel], links)
        else:
            guess = apply_words(apply_rules(linked))
            if not CJK.search(guess):
                out = guess
            else:
                missing.append((kind, skel if links else linked))
                out = stripped

    lead = text[: len(text) - len(text.lstrip())]
    tail = text[len(text.rstrip()):]
    return lead + out.translate(PUNCT) + tail


def slug(title: str) -> str:
    """GitHub 风格锚点：小写、去标点、空格转 -，中文保留。"""
    s = title.strip().lower()
    s = re.sub(r"[`*\\]", "", s)
    s = re.sub(r"[^\w\u4e00-\u9fff \-]", "", s)
    s = s.replace(" ", "-")
    # GitHub 锚点保留连续连字符（"A / B" -> "a--b"），不要折叠
    return s


def convert_table_row(line: str, missing: list) -> str:
    parts = re.split(r"(?<!\\)\|", line)
    for i in range(1, len(parts) - 1):
        parts[i] = tr(parts[i], missing, "cell")
    return "|".join(parts)


def convert_toc_line(line: str, missing: list) -> str:
    """TOC 行 '  - [标题](#锚点)'：标题查表，锚点按英文重算。"""
    m = re.match(r"^(\s*- )\[(.*)\]\(#(.*)\)$", line)
    if not m:
        return tr(line, missing, "prose")
    indent, title, _anchor = m.groups()
    if not CJK.search(title):
        return line
    en = TEXT.get(title.strip())
    if en is None:
        missing.append(("toc", title.strip()))
        return line
    return f"{indent}[{en}](#{slug(en)})"


def convert_heading(line: str, missing: list) -> str:
    m = re.match(r"^(#{1,6} )(.*)$", line)
    if not m:
        return line
    hashes, title = m.groups()
    # 先按带链接的整串查表，保住 "提交到[这里]" 这类链接；没命中再走骨架/兜底
    if title.strip() in TEXT:
        return hashes + TEXT[title.strip()]
    return hashes + tr(title, missing, "head")


def convert(readme: str) -> tuple[str, list]:
    missing: list = []
    out = []
    for line in readme.split("\n"):
        if line.startswith("|"):
            out.append(convert_table_row(line, missing))
        elif re.match(r"^\s*- \[.*\]\(#.*\)$", line):
            out.append(convert_toc_line(line, missing))
        elif re.match(r"^#{1,6} ", line):
            out.append(convert_heading(line, missing))
        else:
            out.append(tr(line, missing, "prose"))
    # 全角标点统一成 ASCII（表内译文走查表路径，tr() 里没经过 PUNCT）
    result = "\n".join(out).translate(PUNCT)
    # 中文全角括号转 ASCII 后常常丢掉前面的空格："AX201（AirportItlwm）" -> "AX201(AirportItlwm)"
    result = re.sub(r"([\w*`])\((?!\))", r"\1 (", result)
    return result, missing


def main() -> int:
    ap = argparse.ArgumentParser(description="由 README.md 生成 README_en.md")
    ap.add_argument("--check", action="store_true", help="只报告未翻译条目")
    args = ap.parse_args()

    readme = README.read_text(encoding="utf-8")
    result, missing = convert(readme)

    # 语言切换行：英文版里应指回中文版（标题和目录两处）
    result = result.replace(
        "## English Version: [Hackintosh long-term maintenance model EFI and "
        "installation tutorial](README_en.md)",
        "## Chinese Version: [Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理](README.md)",
        1,
    )
    result = result.replace(
        "- [English Version: Hackintosh long-term maintenance model EFI and "
        "installation tutorial](#english-version-hackintosh-long-term-maintenance-model-efi-and-installation-tutorial)",
        "- [Chinese Version: Hackintosh 黑苹果长期维护机型 EFI 及安装教程整理]"
        "(#chinese-version-hackintosh-黑苹果长期维护机型-efi-及安装教程整理)",
        1,
    )

    uniq = {}
    for kind, text in missing:
        uniq[(kind, text)] = uniq.get((kind, text), 0) + 1

    if args.check:
        print(f"未翻译: {len(uniq)} 条（共出现 {len(missing)} 次）")
        for (kind, text), n in sorted(uniq.items(), key=lambda kv: -kv[1]):
            print(f"[{kind}] x{n}\t{text}")
        return 1 if uniq else 0

    if uniq:
        print(f"⚠️ {len(uniq)} 条未翻译，保留中文原文（--check 查看）", file=sys.stderr)

    README_EN.write_text(result, encoding="utf-8")
    print(f"✓ 已写入 {README_EN}（{len(result.splitlines())} 行，未翻译 {len(uniq)} 条）")
    return verify(readme, result)


def verify(zh: str, en: str) -> int:
    """结构自检：行数 / 表格列数 / 链接数 / 中文残留。不一致返回 1。"""
    zl, el = zh.split("\n"), en.split("\n")
    cols = lambda l: len(re.split(r"(?<!\\)\|", l)) if l.startswith("|") else None
    problems = []
    if len(zl) != len(el):
        problems.append(f"行数 {len(zl)} != {len(el)}")
    bad = [i + 1 for i in range(min(len(zl), len(el))) if cols(zl[i]) != cols(el[i])]
    if bad:
        problems.append(f"表格列数不一致 {len(bad)} 行（首个：第 {bad[0]} 行）")
    if zh.count("](") != en.count("]("):
        problems.append(f"链接数 {zh.count('](')} != {en.count('](')}")
    leftover = [i + 1 for i, l in enumerate(el)
                if CJK.search(l) and "Chinese Version" not in l]
    if leftover:
        problems.append(f"残留中文 {len(leftover)} 行（首个：第 {leftover[0]} 行）")
    for p in problems:
        print(f"⚠️ {p}", file=sys.stderr)
    if not problems:
        print("✓ 结构自检通过（行数 / 列数 / 链接数 / 无中文残留）")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
