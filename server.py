# -*- coding: utf-8 -*-
"""零依赖运行入口：标准库 http.server，无需安装 Flask。

用法：python server.py
"""
import json
import os
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

import assistant

BASE = os.path.dirname(os.path.abspath(__file__))


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self, obj):
        self._send(200, json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8")

    def _file(self, rel, ctype):
        path = os.path.join(BASE, rel)
        if os.path.exists(path):
            with open(path, "rb") as f:
                self._send(200, f.read(), ctype)
        else:
            self._send(404, "Not Found", "text/plain; charset=utf-8")

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self._file("templates/index.html", "text/html; charset=utf-8")
        elif path == "/static/style.css":
            self._file("static/style.css", "text/css; charset=utf-8")
        elif path == "/api/categories":
            self._json({"categories": assistant.categories()})
        elif path == "/api/books":
            self._json({"books": assistant.all_books()})
        else:
            self._send(404, "Not Found", "text/plain; charset=utf-8")

    def do_POST(self):
        path = self.path.split("?")[0]
        if path == "/api/recommend":
            length = int(self.headers.get("Content-Length", 0))
            try:
                data = json.loads(self.rfile.read(length).decode("utf-8"))
            except Exception:
                data = {}
            q = (data.get("message") or "").strip()
            if not q:
                self._send(400, json.dumps({"error": "消息不能为空"}, ensure_ascii=False),
                           "application/json; charset=utf-8")
                return
            self._json(assistant.recommend(q))
        else:
            self._send(404, "Not Found", "text/plain; charset=utf-8")

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.log_date_time_string(), fmt % args))


def main(port=5000):
    httpd = HTTPServer(("0.0.0.0", port), Handler)
    url = "http://127.0.0.1:%d" % port
    print("校园二手书智能推荐系统已启动：%s" % url)
    print("按 Ctrl+C 停止服务。")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")


if __name__ == "__main__":
    main()
