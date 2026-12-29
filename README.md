# hello-flask

最小 Flask Web 服务：提供欢迎接口与部署后健康检查接口，监听 `8003` 端口。

## 接口

| 方法 | 路径 | 响应 |
|---|---|---|
| GET | `/` | `200` + `{"message": "Hello from Flask!"}` |
| GET | `/health` | `200` + `{"status": "ok"}` |
| GET | `/name` | `200` + `{"name": "邓亚州"}` |

## 本地运行（Python 3.11）

优先使用 `uv`（没有则用 `conda` 建 Python 3.11 环境）：

```bash
uv venv --python 3.11 .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt

python app.py
# 打开 http://localhost:8003/ 与 http://localhost:8003/health
```

## 本地质量门禁

```bash
ruff format --check .
ruff check .
pytest --cov --cov-fail-under=80
```

> 本地不强制安装 Docker；`docker build` 由 CI 云端 runner 与部署服务器执行。

## Docker

```bash
docker build -t hello-flask:latest .
docker run --rm -p 8003:8003 --name hello-flask hello-flask:latest
# 国内服务器可加速依赖安装：
# docker build --build-arg PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple -t hello-flask:latest .
# 国内服务器可替换基础镜像源：
# docker build --build-arg BASE_IMAGE=docker.m.daocloud.io/library/python:3.11-slim -t hello-flask:latest .
```

## CI/CD

- `CI`（`.github/workflows/ci.yml`）：PR 到 `main` 时跑格式、lint、测试与覆盖率、`docker build`；全绿才可合并。
- `CD`（`.github/workflows/cd.yml`）：合并 `main` 后由 GitHub Actions 自动 SSH 到服务器，将代码部署到登录用户家目录 `$HOME/hello-flask`，构建镜像、替换自身旧容器并在 `8003`-`8010` 区间自动选空闲主机端口，最后执行 `curl -fsS http://localhost:<PORT>/health` 健康检查。
- 需由仓库管理员在 `GitHub → Settings → Secrets and variables → Actions` 配置三项 Secrets（密钥不进 Git）：

| Secret | 说明 |
|---|---|
| `SSH_PRIVATE_KEY` | 登录服务器的私钥全文，保留 `BEGIN/END` 与换行 |
| `SSH_HOST` | 服务器公网 IP 或域名 |
| `SSH_USER` | 服务器登录用户 |

服务器需安装 Docker（部署用户需能直接执行 `docker`，或具备免密 `sudo -n docker` 权限），并放行安全组/防火墙的 `8003`-`8010` 端口段。最终落地端口以 CD 日志为准。

项目上下文、需求验收标准、进度与工程规范见 `standards/`。
