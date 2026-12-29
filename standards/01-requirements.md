# 01 · 需求 / 活 PRD 〔本项目活记忆 · AI 维护〕

> **作用**:这是本项目唯一的需求文档。所有新功能、缺陷、技术债都追加到这里,不要另起多个 PRD 文件。
> **更新时机**:每次有新需求、需求变更、验收标准变化时更新。

---

## 1. 需求来源

| 类型 | 来源 | 进入方式 |
|---|---|---|
| 功能需求 Feature | 用户 / 老师 / 产品 / 客户 | 写成用户故事 |
| 缺陷 Bug | 测试 / 线上日志 / 用户反馈 | 写复现步骤和期望结果 |
| 技术债 Tech Debt | 开发 / Review / CI/CD 故障 | 写影响和修复目标 |

---

## 2. Issue 生命周期

| 阶段 | 状态 | 动作 |
|---|---|---|
| 提出 | Open | 写清场景、目标、验收标准 |
| 排期 | Backlog / Todo | 决定优先级和负责人 |
| 开发 | In Progress | 从 main 开 feature 分支 |
| 评审 | In Review | 提 PR,等待 CI 和 Review |
| 合并 | Done | PR 合并 main,自动关闭 Issue |
| 验收 | Verified | 按验收标准确认 |

**追踪规则**:分支名带 Issue 号,PR 描述写 `closes #<编号>`。

---

## 3. 用户故事模板

```text
### US-<编号> <一句话标题> · 状态: Backlog
作为 <角色>,
我想要 <能力>,
以便 <价值>。

验收标准:
- AC1: Given <前提>,When <动作>,Then <可验证结果>。
- AC2: <补充标准>

技术备注:
- <可选:约束、边界、风险>
```

---

## 4. 需求清单

### US-1 初始化项目工程化与 CI/CD · 状态: Verified

作为 **项目开发者**,
我想要 项目具备基础工程结构、测试、CI 与 CD,
以便 后续每次开发都能自动检查并自动部署到 8003 端口。

验收标准:
- AC1: Given 本地仓库只有 `standards/` 且尚无提交,When 按六步流程建仓并从 `main` 切出 feature 分支开发,Then 所有代码提交都在 feature 分支,`main` 无直接提交。
- AC2: Given feature 分支已推送并创建 PR,When CI 执行,Then `ruff format --check .`、`ruff check .`、`pytest --cov --cov-fail-under=80` 与 `docker build` 全部通过(全绿)。
- AC3: Given CI 全绿且人类 Review 通过,When 人类在网页或命令行合并 PR 到 `main`(保留分支),Then CD 由 GitHub Actions 自动触发,无需人工 SSH 部署。
- AC4: Given CD 部署完成,When 访问 `http://<SSH_HOST>:<PORT>/health` 与 `http://<SSH_HOST>:<PORT>/`,Then 两个地址均返回 200 且响应体符合 US-2、US-3 约定;部署日志打印最终落地端口。
- AC5: Given 每个阶段完成,Then `standards/PROGRESS.md` 已按时间倒序更新状态、TODO、ADR 与 GOTCHAS。

技术备注:
- 建仓后、CD 触发前,人类必须配置 `SSH_PRIVATE_KEY` / `SSH_HOST` / `SSH_USER` 三个 Secrets;取值登记在 `00-project-context.md` 第 6 节。
- AI 发起 PR 并汇报 CI 后停下,绝不自行合并。

### US-2 根路径返回欢迎 JSON · 状态: Verified

作为 **首次打开服务的访客或开发者**,
我想要 访问根路径得到一句欢迎 JSON,
以便 立刻确认服务已启动且能通过 8003 端口正常访问网页。

验收标准:
- AC1: Given Flask 服务监听 `8003` 端口,When 发送 `GET /`,Then 状态码为 `200`,`Content-Type` 为 `application/json`,响应体为包含欢迎消息的 JSON(例如 `{"message": "Hello from Flask!"}`)。
- AC2: Given 服务运行中,When 对 `/` 发送非 GET 请求(如 `POST /`),Then 返回 `405 Method Not Allowed`,不产生 5xx。
- AC3: Given 存在 `tests/test_app.py`,When 执行 `pytest`,Then 有专门用例断言 `GET /` 的状态码与欢迎消息字段值(禁止 `assert result is not None` 类凑数断言)。

技术备注:
- 欢迎语内容可微调,但必须保持 JSON 格式且为一句可读的欢迎文本;具体文案定下后同步更新本 AC 与测试。

### US-3 提供健康检查接口 · 状态: Verified

作为 **CI/CD 部署流水线与运维监控**,
我想要 一个固定、轻量的健康检查接口,
以便 部署完成后自动判定服务可用,失败时让流水线红灯。

验收标准:
- AC1: Given Flask 服务监听 `8003` 端口,When 发送 `GET /health`,Then 状态码为 `200`,响应体精确等于 `{"status":"ok"}`。
- AC2: Given 任意次重复调用 `GET /health`,When 不依赖数据库、外部网络或密钥,Then 每次响应稳定一致、无副作用。
- AC3: Given CD 部署脚本执行到最后一步,When 运行 `curl -fsS "http://localhost:${PORT}/health"`,Then 返回成功;若接口异常则脚本因 `set -e` 立即失败,Actions 显示红灯。

技术备注:
- 健康检查路径固定为 `/health`,与 `00-project-context.md` 第 6 节 `<HEALTHCHECK>` 一致。

### US-4 新增 GET /name 接口 · 状态: Verified

作为 **访问服务的用户**,
我想要 通过 `GET /name` 获取指定姓名,
以便 验证新增接口可按约定返回内容。

验收标准:
- AC1: Given Flask 服务监听 `8003` 端口,When 发送 `GET /name`,Then 状态码为 `200`、`Content-Type` 为 `application/json`,响应体精确等于 `{"name": "邓亚州"}`。
- AC2: Given 服务运行中,When 对 `/name` 发送非 GET 请求(如 `POST /name`),Then 返回 `405 Method Not Allowed`。
- AC3: Given `tests/test_app.py`,When 执行 `pytest`,Then 有专门用例断言 `/name` 的状态码与精确 JSON 响应体。
- AC4: Given PR 通过 CI 并由人类合并 `main`,When CD 自动部署完成,Then 部署后 `GET /name` 返回上述 JSON 且 `GET /health` 仍返回 `{"status":"ok"}`。

技术备注:
- 响应格式经用户于 2026-12-29 确认选用 JSON `{"name": "邓亚州"}`,与现有接口风格一致;姓名文本按用户原样使用「邓亚州」。

---

## 5. 非功能需求

- **安全**:密钥只进 Secrets,不进 Git;代码与文档不出现私钥、密码、Token。
- **可维护**:一需求一分支一 PR,PR 尽量小于 400 行;目录结构遵循 `00` 第 3 节。
- **可测试**:两个接口均须有 pytest 单元测试,核心代码覆盖率 `>=80%`。
- **可部署**:镜像只装运行依赖;部署脚本幂等(`docker rm -f hello-flask` 替换自身旧容器),主机端口优先 `8003`、在 `8003`-`8010` 区间自动回退,部署后必须健康检查。
- **可复现**:本地环境按 `05` 第 6 节用 conda 建 Python 3.11 环境,依赖拆分 `requirements.txt` 与 `requirements-dev.txt`。
