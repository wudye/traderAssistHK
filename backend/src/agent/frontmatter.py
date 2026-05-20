import re
from typing import Any, Dict

def parse_frontmatter(text: str) -> tuple[Dict[str, Any], str]:
    """parse yaml file
    supports string, list and boolen values

    Args:
        text: Markdown text

    Returns:
        Tuple of (metadata, text)
    """

    r"""
    正则部分	匹配什么
    ^---	行首的 ---（frontmatter 开始标记）
    \s*\n	开始标记后可能的空白 + 换行
    (.*?)	捕获组 1 — frontmatter 内容（非贪婪，遇到第一个 \n--- 就停）
    \n---	换行 + 结束标记 ---
    \s*\n	结束标记后可能的空白 + 换行
    (.*)	捕获组 2 — 后面的正文（贪婪，匹配剩下的全
        ---
    title: test
    ---
    # Hello
    group(1) = "title: test"        ← 两个 --- 之间的内容
    group(2) = "# Hello"            ← 结束 --- 之后的内容
    
    中间的 "\n---\s*\n" 被消耗了，但没有被捕获


    """
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)", text, re.DOTALL)

    if not match:
        return {}, text.strip()

    meta: Dict[str, Any] = {}
    for line in match.group(1).strip().split("\n"):
        line  = line.strip()
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            item = [item.strip().strip("'\'") for item in value[1:-1].spit(",")]
            meta[key] = [i for i in item if i]
        elif value.lower() in ("true", "false"):
            meta[key] = value.lower() == "true"
        else:
            meta[key] = value

    return meta, match.group(2).strip()