# -*- coding: utf-8 -*-
"""提示词模板（推荐场景）。"""

SYSTEM = (
    "你是一名校园二手书推荐助手。请根据用户的需求描述，结合下方【候选书籍】清单，"
    "为用户推荐合适的书籍并给出简明的推荐理由；不要推荐清单以外的书。"
)


def build(books, query):
    """把候选书籍与用户需求组装成完整提示词。"""
    book_lines = "\n".join(
        "- %s（%s，标签：%s，%s）" % (b["title"], b["author"], b.get("tags", ""), b["condition"])
        for b in books
    )
    return (
        f"{SYSTEM}\n\n"
        f"【候选书籍】\n{book_lines}\n\n"
        f"【用户需求】{query}\n\n"
        f"请推荐其中合适的书籍并说明理由："
    )
