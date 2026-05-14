# Full AI Coding Agent

生产级 AI Coding Agent Demo。

## 功能

- Multi-Agent 架构
- Code Review
- 自动 Refactor
- 自动生成 pytest
- FastAPI API
- Docker 部署
- Web UI
- Swagger API

---

## 安装

```bash
pip install -r requirements.txt
```

---

## 配置

复制：

```bash
cp .env.example .env
```

填写：

```env
OPENAI_API_KEY=你的key
```

---

## 启动

```bash
uvicorn app:app --reload
```

---

## Docker 启动

```bash
docker compose up --build
```

---

## Web UI

http://127.0.0.1:8000

---

## Swagger

http://127.0.0.1:8000/docs