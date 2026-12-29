# PROGRESS · hello-flask 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-12-29 · by AI)

- **阶段**:六步流程第④步完成,停在 ✋ 确认门 4(等待人类确认本地自检结果)
- **上一步完成**:本地 CI 自检全绿——ruff 格式/lint、`pytest --cov --cov-fail-under=80`(4 通过,覆盖率 93.33%)、8003 端口真实 HTTP 冒烟(`/` 与 `/health` 均 200 且响应符合验收标准)。
- **下一步 (TODO 第一条)**:人类确认 → 第⑤步 push 分支并创建 PR,等待云端 CI(含 `docker build`)。
- **阻塞项**:无;Secrets 三项已核对就位。

---

## 待办清单 (TODO,按优先级)

### 第一批 · 建档与门禁 ①

- [x] 读取 `standards/README.md`、`00`、`01`、`PROGRESS` 与 `02~06`
- [x] 填写 `standards/00-project-context.md`(项目身份、技术栈、目录地图、质量门槛、8003 端口与部署占位符)
- [x] 填写 `standards/01-requirements.md`(US-1 工程化与 CI/CD、US-2 欢迎接口、US-3 健康检查接口,均带验收标准)
- [x] 初始化 `standards/PROGRESS.md`,写下第一批 TODO
- [x] 人类确认 `00` / `01` / `PROGRESS` 内容(2026-12-29 回复「开始实现」)

### 第二批 · 六步交付流程(逐门确认)

- [x] 第①步:建仓 `dengyazhou/hello-flask`,`main` 最小引导提交 `84865db` 已推送
- [x] 确认门 1:人类已配置并核对 `SSH_PRIVATE_KEY` / `SSH_HOST` / `SSH_USER`
- [x] 第②步:从最新 `main` 切 `feature/1-project-init` 分支,人类确认分支名
- [x] 第③步·模块1:`app.py`(`GET /`、`GET /health`)+ `tests/test_app.py` + `pyproject.toml`,4 测试通过、覆盖率 93.33%、ruff 全绿
- [x] 确认门 3(模块1):人类确认「可以,进入模块 2」
- [x] 第③步·模块2:`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`README.md`、`.github/workflows/ci.yml` 与 `cd.yml`,同步更新 `00` 目录地图
- [x] 确认门 3(模块2):人类确认「可以」
- [x] 第④步:本地自检全绿(ruff 格式/lint、4 测试通过、覆盖率 93.33%、8003 端口 HTTP 冒烟通过;本地未跑 docker)
- [ ] ✋ 确认门 4:等待人类确认自检结果后进入第⑤步
- [ ] 第⑤步:push feature 分支并 `gh pr create`,确认 PR 链接与 CI 状态(含云端 `docker build`)
- [ ] 第⑥步:✋ AI 硬停;人类 Review 并合并(默认保留分支);合并后 AI 盯 CD,汇报最终端口与 `/health` 结果

---

## 关键决策记录 (ADR)

| 日期 | 决策 | 理由 |
|---|---|---|
| 2026-12-29 | 容器内端口固定 `8003`,主机端口优先 `8003`、在 `8003`-`8010` 自动回退 | 满足“端口 8003 打开网页”,同时遵循 `05` 第 4 节避免 `port is already allocated` |
| 2026-12-29 | 生产镜像只装 `requirements.txt`,pytest/pytest-cov/ruff 放 `requirements-dev.txt` | 遵循 `05` 第 4 节,镜像小而构建快 |
| 2026-12-29 | 本地自检不强制 `docker build`,由 CI 与服务器承担 | 遵循 `05` 第 2 节,降低本地环境负担 |
| 2026-12-29 | 应用入口用根目录单文件 `app.py`,测试放 `tests/test_app.py` | 需求最小,避免过度分层;仍在 `00` 目录地图内 |
| 2026-12-29 | 用 `pyproject.toml` 统一 ruff(line-length 100)与 pytest(`pythonpath = ["."]`) | 修复直接跑 `pytest` 时 `app` 模块导入失败,同时落实 `02` 行宽标准 |

---

## 已知坑 (GOTCHAS)

- 暂无;真实踩坑后按「现象:根因;解决;验证」格式追加,并判断是否反哺 `02~06`。

---

## 里程碑 (DONE)

- [x] 2026-12-29 建档完成:`00-project-context.md`、`01-requirements.md`、本文件第一批 TODO 已就绪,待人类确认。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
