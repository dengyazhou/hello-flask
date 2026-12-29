# 00 · 项目上下文 〔本项目活记忆 · AI 维护〕

> **作用**:这是项目的“身份档案”。AI 接管项目时先读这里,了解项目目标、技术栈、目录、部署取值。
> **更新时机**:架构、技术栈、目录结构、端口、部署目录、重要约束变化时更新。
> **填写方式**:把 `<...>` 替换成真实内容;用不到的行删掉。

---

## 1. 项目是什么

- **项目名称**:`hello-flask`
- **一句话目标**:提供一个最小可部署的 Flask Web 服务,用两个接口验证服务可用性与部署后健康检查。
- **使用者/受益者**:项目开发者与课程学员(本地开发与 CI/CD 实践);部署流水线与运维监控(自动健康检查)。
- **核心功能**:
  - `GET /`:返回一句欢迎 JSON,用于确认网页可通过端口打开。
  - `GET /health`:固定返回 `{"status":"ok"}`,供部署后健康检查。
- **输入/数据**(如有):无外部输入、无数据库、无敏感数据;不涉及数据文件入库。

## 2. 技术栈

| 层 | 选型 | 理由 |
|---|---|---|
| 语言/运行时 | Python 3.11 | 用户指定;稳定且与课程/本地 conda 环境一致 |
| Web/API 框架 | Flask | 用户指定;最小 Web 服务,依赖轻、上手快 |
| 测试 | pytest(+ pytest-cov) | 用户指定;接口测试简洁,覆盖率可机检 |
| 格式/静态检查 | ruff(`ruff format` + `ruff check`) | 用户指定;一条工具覆盖格式与 lint |
| 打包/运行 | Docker | 用户指定;生产镜像只装运行依赖,便于 CD 幂等部署 |
| CI/CD | GitHub Actions | 通用、可视化、适合教学与团队协作 |

## 3. 目录地图

```text
hello-flask/
├── standards/                 # AI 项目记忆与通用规范
├── app.py                     # Flask 应用入口与两个路由
├── tests/
│   └── test_app.py            # 接口单元测试
├── requirements.txt           # 生产运行依赖(Flask)
├── requirements-dev.txt       # 本地/CI 检查依赖(pytest、pytest-cov、ruff)
├── pyproject.toml             # ruff(line-length 100)与 pytest/coverage 配置
├── Dockerfile                 # 生产镜像构建
├── .gitignore                 # 忽略 __pycache__、.venv、.pytest_cache 等
├── .github/workflows/
│   ├── ci.yml                 # PR 门禁:格式、lint、pytest+覆盖率、docker build
│   └── cd.yml                 # main 合并后 SSH 部署 + 健康检查
├── README.md                  # 启动、测试与部署说明
└── standards/templates/       # Issue / PR 模板(随 standards 复制而来)
```

> 新增目录前先更新本节,避免项目越做越散。

## 4. 质量门槛

| 类型 | 本项目标准 |
|---|---|
| 格式检查 | `ruff format --check .` |
| 静态检查 | `ruff check .` |
| 单元测试 | `pytest` |
| 覆盖率 | `>=80%`(`pytest --cov --cov-fail-under=80`,本地与 CI 同跑) |
| 构建 | `docker build` 成功(CI 必跑;**本地不强制**,见 `05` 第 2 节) |
| 业务/模型指标 | 接口门禁:`GET /` 返回 200 与欢迎 JSON;`GET /health` 返回 200 且精确为 `{"status":"ok"}` |

## 5. 不变约束

- 密钥、密码、私钥、Token **绝不写进代码或文档**,只进 GitHub Secrets / 环境变量。
- 本项目无大文件、数据集或模型产物;任何此类文件默认不进 Git。
- `main` 分支受保护,日常开发必须走 feature 分支 + PR;严禁直接 push `main`。
- CI 红灯不合并;flaky test 必须根治,不靠重跑掩盖。
- PR 由 AI 发起,**审核与合并由人类执行**;合并默认保留分支(不加 `--delete-branch`)。
- 本地不强制安装 Docker;镜像构建由 CI 与服务器完成。
- 远程部署脚本必须 `set -e`,并以 `curl -fsS http://localhost:<PORT>/health` 作为最后一步健康检查。
- 部署用户需能直接执行 `docker`,或具备免密 `sudo -n docker` 权限;目录放在 `$HOME` 下避免 `/opt` 权限问题。

## 6. 部署/CI 占位符取值

> `guides/` 和 workflow 里的通用占位符,在本项目里的真实值只写这里。

| 占位符 | 本项目取值 | 说明 |
|---|---|---|
| `<APP>` | `hello-flask` | 镜像名与容器名 |
| `<DEPLOY_DIR>` | `$HOME/hello-flask` | 登录用户家目录(非 root 用户也可写;原 `/opt/hello-flask` 曾因权限不足失败) |
| `<PORT>` | `8003` | 主机优先端口,也是默认访问端口 |
| `<PORT_MAX>` | `8010` | 主机端口回退区间上限(`8003`-`8010`,见 `05` 第 4 节) |
| `<CONTAINER_PORT>` | `8003` | 容器内固定监听端口 |
| `<PYVER>` | `3.11` | Python 版本 |
| `<HEALTHCHECK>` | `/health` | 健康检查地址 |
| `<SSH_USER>` | 待人类确认(如 `deploy` 或 `root`) | 以 GitHub Secrets 实际配置为准,不写死在代码里 |
| `<SSH_HOST>` | 待人类确认(服务器公网 IP 或域名) | 配 `SSH_HOST` Secret;不写进 Git |

> 防火墙/安全组需放行主机预留端口段 `8003`-`8010`;最终落地端口以 CD 日志为准。
