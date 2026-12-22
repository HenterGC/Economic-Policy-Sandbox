# 部署与复核

## 1. 本机服务

先按首页安装依赖。在同一终端设置一个随机密钥并启动服务。

```sh
export POLICY_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python backend/server.py
```

密钥只在本次 shell 中有效。实际部署时由密钥管理器向后端和 Dify 注入相同的值，不要提交到 Git。默认监听 127.0.0.1 的 18764 端口。SQLite 数据保存在 backend/state 下，可通过 POLICY_DATA 指定其他目录。

## 2. 工作流

1. 在本地 Dify 导入 workflow/sandbox.yml（DSL 0.7.0）。这是需要重新绑定的模板，按实例版本核对 Agent 和 OpenAI 兼容模型插件。
2. 分别为 P、C、M 建库，将 knowledge-base 下相应前缀的 Markdown 文件导入对应库。为三个检索节点重新选择数据集，设置可用的嵌入模型。
3. 在政府、企业、居民和其余三个生成节点选择自己的可用模型，替换 YOUR_MODEL。按环境核对工具可用性。只向获准的模型发送资料。
4. 两个 HTTP 节点分别请求 /context 与 /run。将 X-Policy 的 REDACTED 替换为 Dify 中配置的密钥变量。模板使用 host.docker.internal 访问宿主机。容器无法访问本机回环地址时，可将服务置于同一私有容器网络并改用内部服务地址。不要将接口直接暴露到公网。
5. 在新对话中提交一个假设情景，检查返回的 SIM 编号。继续追问、变更参数，再用独立对话确认历史不会混入。请求 ID 应全局唯一，只有同一请求的重试才复用。

## 3. 接口边界

所有请求均使用 POST JSON 和 X-Policy 请求头。/context 接受 session，返回最近三条历史片段。/run 的存档示例见 tests/smoke.py。/lookup 共用后端的查询与推演逻辑。直接请求模型时可设 POLICY_BASE（默认本机 8080 端口下的 /v1）与 POLICY_MODEL。Dify 已生成完整报告时，写入不依赖该模型端点。

服务按会话号过滤历史，持有共享密钥的调用方仍能指定会话号。只适合可信的课堂环境。多人在线部署前需增加用户认证和会话归属校验。
