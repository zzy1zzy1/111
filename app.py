# -*- coding: utf-8 -*-
"""《人工智能导论》课程设计 —— 校园二手书智能推荐系统（Flask 入口）。"""
from flask import Flask, jsonify, render_template, request

import assistant

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True) or {}
    q = (data.get("message") or "").strip()
    if not q:
        return jsonify({"error": "消息不能为空"}), 400
    return jsonify(assistant.recommend(q))


@app.route("/api/categories")
def categories():
    return jsonify({"categories": assistant.categories()})


@app.route("/api/books")
def books():
    return jsonify({"books": assistant.all_books()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
