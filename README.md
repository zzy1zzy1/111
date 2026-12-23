# 校园二手书智能推荐系统（基于内容推荐 + 大语言模型）

《人工智能导论》课程设计项目。面向在校学生的校园二手书智能推荐网站，
采用「内容推荐（TF-IDF 余弦相似度）+ 大语言模型生成推荐语」的技术路线。

## 功能特性

- 📚 输入需求描述，推荐匹配的二手书（教材 / 考研 / 编程 / 文学 / 经济 / 英语等）
- 🔍 基于字符二元组 TF-IDF 余弦相似度的内容推荐（纯标准库）
- 🧠 接入 DeepSeek 大模型生成推荐理由（配置 API Key 后启用）
- 🧭 未配置 API Key 时自动回退到离线推荐模式，开箱即用
- 🏷️ 分类快捷筛选、书籍卡片展示（书名 / 作者 / 价格 / 成色 / 标签）

## 运行环境

- Windows / macOS / Linux
- Python 3.8+
- 仅需安装 Flask；大模型调用使用标准库，无需 requests

## 安装与运行

### 方式一：零依赖运行（推荐）

只要电脑装了 Python 即可，无需安装任何第三方库：

- Windows：双击 `start.bat`
- 或命令行执行：

```bash
python server.py
```

启动后浏览器自动打开 <http://127.0.0.1:5000>。

### 方式二：Flask 版

```bash
pip install -r requirements.txt
python app.py
```

## 配置大模型（可选）

复制 `.env.example` 为 `.env` 并填写：

```
DEEPSEEK_API_KEY=sk-你的key
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

未配置时系统直接返回离线推荐的书籍列表。

## 架构说明

```
用户需求描述
   │
   ▼
Flask / http.server 后端
   │
   ▼
推荐编排 (assistant.py)
   ├── 内容推荐 (recommender.py)：TF-IDF 余弦相似度，召回 Top-K 书籍
   ├── 已配置 API Key：提示词组装 (prompts.py) → DeepSeek 生成推荐语
   └── 未配置 API Key：离线回退，直接返回书籍列表
```

## 关键提示词记录（用于课程设计报告第 5 章）

1. **需求分析**：“请为校园二手书推荐系统列出功能清单，面向在校学生，按核心功能与扩展功能分类。”
2. **方案设计**：“用内容推荐做一个校园二手书推荐网站，给出低成本、易部署的技术选型。”
3. **代码生成**：“用 Flask 实现推荐接口，先用 TF-IDF 余弦相似度召回候选书籍，未配置 API Key 时直接返回书籍列表，逐步解释。”
4. **系统提示词**（见 `prompts.py`）：“你是一名校园二手书推荐助手……不要推荐清单以外的书。”

## 目录结构

```
campus-book-recommend/
├── books.json            # 二手书数据
├── recommender.py        # 内容推荐（TF-IDF）
├── assistant.py          # 推荐编排
├── llm_client.py         # DeepSeek 客户端
├── prompts.py            # 提示词模板
├── app.py                # Flask 入口
├── server.py             # 零依赖入口
├── templates/index.html
├── static/style.css
├── requirements.txt
├── .env.example
├── .gitignore
├── start.bat / start.sh
└── README.md
```
