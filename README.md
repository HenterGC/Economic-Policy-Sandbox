# 经济政策沙盘 · Economic Policy Sandbox

一个基于 Dify Chatflow 的经济政策三方推演工作流，附带政策/统计/口径分库知识库、核查节点和 FastAPI + SQLite 会话存档。

以家电补贴比例提高为例：谁会提前购买，企业要垫付多少资金，政府的预算压力又会怎样变化？沙盘把政策条文、统计实绩和指标口径分开检索，让政府、企业和居民分别阅读证据与本轮对话的历史方案，总控节点汇总分歧，再由核查节点复查数字和因果关系，最后生成简短说明并写入 SQLite，供下一轮比较。[English](#english)

```mermaid
flowchart TD
 Q[用户提问] --> P[政策条文]
 Q --> C[统计实绩]
 Q --> M[指标口径]
 P & C & M --> E[合并证据]
 E --> H[读取会话历史]
 H --> G[政府]
 H --> B[企业]
 H --> R[居民]
 G & B & R --> S[总控推演]
 S --> A[核查依据与数字] --> T[一分钟看懂]
 T --> D[存档并返回编号]
```

## 五分钟验证存档

使用 Python 3.12，在仓库根目录运行以下命令。示例使用 macOS 或 Linux 的 shell。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tests/smoke.py
```

测试用虚构的三方意见跑通三个代码节点，向 FastAPI 提交报告，检查鉴权、缺失字段、重复请求和不同会话的历史查询。临时数据库自动清理，无需连接模型。完整推演需要按[部署指南](docs/deploy.md)配置 Dify、模型和知识库。

## 仓库导览

| 位置 | 内容 |
|---|---|
| [工作流](workflow/sandbox.yml) | Dify Chatflow 模板，16 个节点，含三方提示词和报告核查逻辑 |
| [代码节点](workflow/nodes) | 合并证据、准备存档和提取存档编号 |
| [知识库](knowledge-base) | 33 篇政策、9 篇统计实绩和 4 篇指标说明，使用时请核对原文和适用期 |
| [后端](backend/server.py) | 检索、报告存档、会话历史与可选的本地模型接口 |
| [运行摘录](docs/history.md) | 课程期间成功和失败的调试记录 |

## 结果如何解读

模型输出用于讨论参考。补贴金额的简化算式假设最后一个金额是单价，未处理上限、地区及资格条件。销售额变化不能直接等同于 GDP 增量。历史材料有时间边界，模型的复核也不能代替查证。公开版本未连接原课堂的 Dify 服务和推理集群进行端到端复测。

## 来源与分工

本项目源于安徽大学《大数据导论》期末小组作业。

- 高蔡知远（HenterGC）负责总体设计、工作流与智能体、知识库、后端与数据库、实验测试、文档和答辩材料。
- 邵一然负责本地部署与运行环境搭建。
- 第三位组员提供项目使用的计算设备。

公开版移除了原部署标识、凭据、数据库、运行日志和个人材料，保留课程设计与可复现的存档示例。

## English

A Dify Chatflow template for multi-role economic policy simulation (government, business, and households) with separate retrieval collections for policy documents, statistics, and indicator definitions, followed by a synthesis step, a verification node, and SQLite session archiving via FastAPI.

- Includes a 16-node workflow (`workflow/sandbox.yml`), Python node scripts (`workflow/nodes`), 46 curated knowledge-base files (`knowledge-base`), and a backend server (`backend/server.py`).
- Run `python tests/smoke.py` (Python 3.12) to verify the node scripts, FastAPI archiving, auth, and session history without needing a live LLM. Full deployment instructions are in [docs/deploy.md](docs/deploy.md).
- Originally built as a course group project at Anhui University. The public repo removes original credentials, deployment IDs, logs, and databases, and has not been re-tested end-to-end against the original classroom Dify cluster.
