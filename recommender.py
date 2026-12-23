# -*- coding: utf-8 -*-
"""内容推荐模块：基于字符二元组 TF-IDF 余弦相似度的内容推荐（纯标准库）。"""
import json
import math
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
BOOKS_PATH = os.path.join(BASE, "books.json")


def _tokenize(text):
    t = "".join(text.split()).lower()
    if not t:
        return []
    if len(t) == 1:
        return [t]
    return [t[i:i + 2] for i in range(len(t) - 1)]


class Recommender:
    def __init__(self, books_path=BOOKS_PATH):
        with open(books_path, encoding="utf-8") as f:
            self.books = json.load(f)
        self.docs = []
        self.df = Counter()
        for b in self.books:
            text = " ".join([b["title"], b.get("tags", ""), b.get("category", ""), b.get("desc", "")])
            grams = Counter(_tokenize(text))
            self.docs.append(grams)
            for g in grams:
                self.df[g] += 1
        self.n = len(self.docs)

    def _tfidf(self, grams):
        vec = {}
        for g, c in grams.items():
            idf = math.log((self.n + 1.0) / (self.df[g] + 1.0)) + 1.0
            vec[g] = (1.0 + math.log(c)) * idf
        return vec

    def recommend(self, query, k=6):
        """返回 [(相似度, 书籍), ...]，按相似度降序。"""
        qv = self._tfidf(Counter(_tokenize(query)))
        if not qv:
            return []
        nq = math.sqrt(sum(v * v for v in qv.values()))
        results = []
        for i, doc in enumerate(self.docs):
            dv = self._tfidf(doc)
            common = set(qv) & set(dv)
            if not common:
                continue
            dot = sum(qv[g] * dv[g] for g in common)
            nd = math.sqrt(sum(v * v for v in dv.values()))
            results.append((dot / (nq * nd), self.books[i]))
        results.sort(key=lambda x: -x[0])
        return results[:k]

    def all_books(self):
        return self.books

    def categories(self):
        seen = []
        for b in self.books:
            if b["category"] not in seen:
                seen.append(b["category"])
        return seen
