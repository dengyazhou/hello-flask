# PROGRESS · hello-flask 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-12-29 · by AI)

- **阶段**:六步流程第②/③步(切换 root 部署用户的故障修复)——`fix/11-root-scp-path` 已落地,待本地自检与 PR
- **上一步完成**:人类把 Secrets 的 `SSH_USER`/`SSH_PRIVATE_KEY` 换成 root 后重跑 CD(run `52468961971`),SSH 认证通过但 `scp` 报 `/tmp/hello-flask.tar.gz: Permission denied`(与旧用户遗留同名文件冲突);已建 Issue #11,把上传包改为按 `SSH_USER` 隔离的 `/tmp/hello-flask-${SSH_USER}.tar.gz` 并在远程脚本打印 `whoami`,同步反哺 `05-cicd-standards.md`。
- **下一步 (TODO 第一条)**:本地自检 → 建 PR → 人类 Review 并合并 → CD 以 root 重部署,核验日志中的部署用户、端口与 `/health`。
- **阻塞项**:无;待人类合并修复 PR。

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
- [x] 确认门 4:人类确认「继续」
- [x] 第⑤步:push feature 分支、建 Issue #1 与 PR #2;CI run `52442558073` 全绿(含 `docker build`)
- [x] 确认门 5:人类 Review 并合并 PR #2(`015badf`,默认保留分支);AI 未代按 Merge
- [x] 合并后 CD run `52443357365` 失败:`mkdir: cannot create directory '/opt/hello-flask': Permission denied`
- [x] 第②步(修复轮1):`fix/3-cd-nonroot-deploy` + Issue #3;部署目录 `$HOME/hello-flask`、docker 权限探测与 `sudo -n` 回退;PR #4 CI 全绿并由人类合并(`d410b56`)
- [x] CD run `52444927590` 突破权限,但 `FROM python:3.11-slim` 拉取 Docker Hub 超时
- [x] 第②步(修复轮2):从 `main` 切 `fix/5-base-image-mirror` + Issue #5;Dockerfile `ARG BASE_IMAGE`,CD 探测国内镜像源并回退官方源;同步 `05`/`README`/`PROGRESS`
- [x] 第④步(修复轮2):本地自检(格式/lint/pytest+覆盖率/YAML 语法)
- [x] 第⑤步(修复轮2):`fix/5-base-image-mirror` push + PR #6,CI run `52445355317` 全绿
- [x] 第⑥步(修复轮2):人类合并 PR #6(`e205d5f`),CD run `52451577021` 成功,落地端口 `8003`,`/health` 返回 `{"status":"ok"}`

### 第三批 · US-4 新增 GET /name

- [x] 建 Issue #7,从最新 `main` 切 `feature/7-name-endpoint`,人类确认响应格式为 `{"name": "邓亚州"}`
- [x] `app.py` 新增 `/name` 路由、`tests/test_app.py` 新增 2 用例、`README.md` 与 `01-requirements.md` US-4 同步
- [x] 本地 CI 自检全绿(格式/lint、6 测试通过、覆盖率 94.74%、8003 三接口 HTTP 冒烟)
- [x] 第⑤步:PR #8 CI run `52467997594` 全绿,人类合并(`762371d`)
- [x] 第⑥步:CD run `52468286187` 成功,但落地端口漂移至 `8004`(`/health` 返回 `{"status":"ok"}`)
- [x] 第②/③步(修复轮3):Issue #9 + `fix/9-stop-before-port-scan`,`docker rm -f` 前移并反哺 `05-cicd-standards.md`
- [x] 第④/⑤步:本地自检全绿 + PR #10(CI run `52468733840` 全绿),人类合并
- [x] 第⑥步:CD run `52468961971` 成功,落地端口回到 `8003`,`/health` 返回 `{"status":"ok"}`

---

## 关键决策记录 (ADR)

| 日期 | 决策 | 理由 |
|---|---|---|
| 2026-12-29 | 容器内端口固定 `8003`,主机端口优先 `8003`、在 `8003`-`8010` 自动回退 | 满足“端口 8003 打开网页”,同时遵循 `05` 第 4 节避免 `port is already allocated` |
| 2026-12-29 | 生产镜像只装 `requirements.txt`,pytest/pytest-cov/ruff 放 `requirements-dev.txt` | 遵循 `05` 第 4 节,镜像小而构建快 |
| 2026-12-29 | 本地自检不强制 `docker build`,由 CI 与服务器承担 | 遵循 `05` 第 2 节,降低本地环境负担 |
| 2026-12-29 | 应用入口用根目录单文件 `app.py`,测试放 `tests/test_app.py` | 需求最小,避免过度分层;仍在 `00` 目录地图内 |
| 2026-12-29 | 用 `pyproject.toml` 统一 ruff(line-length 100)与 pytest(`pythonpath = ["."]`) | 修复直接跑 `pytest` 时 `app` 模块导入失败,同时落实 `02` 行宽标准 |
| 2026-12-29 | 部署目录从 `/opt/hello-flask` 改为 `$HOME/hello-flask`,docker 自动探测直连或 `sudo -n` | 首次 CD 因 `SSH_USER` 非 root 无权建 `/opt` 目录失败;改家目录即可写并兼容常见非 root 部署用户 |
| 2026-12-29 | Dockerfile `ARG BASE_IMAGE`,CD 按 DaoCloud/1ms/xuanyuan/官方源顺序探测可用基础镜像 | 第二次 CD 国内服务器直连 Docker Hub 拉 `python:3.11-slim` 超时;镜像源自动回退避免手工改 daemon.json |
| 2026-12-29 | CD 上传包路径按 `SSH_USER` 隔离(`/tmp/hello-flask-${SSH_USER}.tar.gz`),远程脚本打印 `whoami` | 切换到 root 后与旧用户遗留 `/tmp/hello-flask.tar.gz` 冲突导致 scp 失败;隔离路径并显式记录部署身份 |

---

## 已知坑 (GOTCHAS)

- 切换 `SSH_USER` 为 root 后重跑 CD(run `52468961971`)报 `scp: dest open "/tmp/hello-flask.tar.gz": Permission denied`:根因是上传包固定路径与旧用户遗留文件冲突、新会话无权覆盖;解决:上传包路径按用户隔离为 `/tmp/hello-flask-${SSH_USER}.tar.gz`,远程脚本打印 `whoami` 核验身份;验证:待修复 PR 合并后 CD 重跑,已反哺 `05-cicd-standards.md` 第 7 节。
- CD run `52468286187` 部署成功但落地端口从 `8003` 漂移到 `8004`:根因是端口扫描在 `docker rm -f hello-flask` 之前,自身旧容器被 `docker ps` 误判为外部占用;解决:先删自身旧容器再扫端口;验证:CD run `52468961971` 落回 `8003`,`/health` 正常;已反哺 `05-cicd-standards.md` 第 4/7 节。
- CD run `52444927590` 报 `failed to resolve reference "docker.io/library/python:3.11-slim": ... i/o timeout`:根因是国内服务器直连 Docker Hub 超时;解决:Dockerfile 参数化 `BASE_IMAGE`,CD 按国内镜像源→官方源探测后传入;验证:CD run `52451577021` 命中 `docker.m.daocloud.io/library/python:3.11-slim` 并成功部署;已反哺 `05-cicd-standards.md` 第 4/7 节与 `README.md`。
- CD run `52443357365` 报 `mkdir: cannot create directory '/opt/hello-flask': Permission denied`:根因是 `SSH_USER` 非 root、对 `/opt` 无写权限;解决:`<DEPLOY_DIR>` 改为 `$HOME/hello-flask`,docker 命令先探测直连/`sudo -n`;验证:PR #4 合并后 CD 已进入 `docker build`,权限问题解决;已反哺 `05-cicd-standards.md` 第 4/7 节与 `00`、`README.md`。
- 直接执行 `pytest` 报 `ModuleNotFoundError: No module named 'app'`:根因是 pytest 默认不把项目根目录加入 `sys.path`;解决:`pyproject.toml` 设 `pythonpath = ["."]`;验证:4 测试通过、覆盖率 93.33%。

---

## 里程碑 (DONE)

- [x] 2026-12-29 建档完成:`00-project-context.md`、`01-requirements.md`、本文件第一批 TODO 已就绪,待人类确认。
- [x] 2026-12-29 PR #2 与 CI 全绿:281 行新增 / 11 文件,覆盖率 93.33%,`docker build` 通过;人类合并(`015badf`),首次 CD 暴露 `/opt` 权限问题。
- [x] 2026-12-29 两轮 CD 故障修复合并(PR #4 `d410b56`、PR #6 `e205d5f`),CD run `52451577021` 部署成功:端口 `8003`,`/health` 返回 `{"status":"ok"}`。
- [x] 2026-12-29 US-4(`GET /name` → `{"name": "邓亚州"}`,PR #8 `762371d`)上线,并修复重部署端口漂移(PR #10);CD run `52468961971` 落回 `8003`,`/health` 正常。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
