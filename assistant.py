# -*- coding: utf-8 -*-
"""推荐编排：内容推荐 + （大模型生成推荐语 or 离线回退）。"""
import llm_client
import prompts
import recommender

_r = recommender.Recommender()
THRESHOLD = 0.03


def categories():
    return _r.categories()


def all_books():
    return _r.all_books()


def recommend(query, k=6):
    hits = _r.recommend(query, k)
    if not hits or hits[0][0] < THRESHOLD:
        return {
            "books": [],
            "reason": "没找到匹配的书籍，试试换个关键词，例如“考研数学”“文学小说”“Python 编程”。",
            "mode": "offline" if not llm_client.has_llm() else "llm",
        }

    books = [h[1] for h in hits]
    if llm_client.has_llm():
        prompt = prompts.build(books, query)
        try:
            reason = llm_client.chat(prompt)
            if reason and reason.strip():
                return {"books": books, "reason": reason.strip(), "mode": "llm"}
        except Exception:
            pass

    return {
        "books": books,
        "reason": "根据你的需求，为你匹配到以下书籍：",
        "mode": "offline",
    }
