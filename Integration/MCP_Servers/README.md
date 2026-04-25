# MCP (Model Context Protocol) 集成指南

## 概述

MCP 允许 AI 助手（如 Roo Code）直接与您的本地工具和数据库进行交互。通过配置 MCP，AI 可以直接查询您的 Zotero 文献库，而无需手动导出数据。

## Zotero MCP 配置

### 1. 获取 Zotero 凭证

1. 访问 [Zotero API Keys 设置页面](https://www.zotero.org/settings/keys)。
2. 记录页面顶部的 **UserID**（一串数字）。
3. 点击 "Create new private key"。
4. 描述填写 "MCP-Integration"，勾选 "Allow library access"。
5. 点击 "Save Key" 并**立即复制生成的 API Key**（它只显示一次）。

### 2. 更新环境变量

打开项目根目录下的 `.env` 文件，将您获取的凭证填入：

```env
ZOTERO_API_KEY=您刚才复制的API_KEY
ZOTERO_USER_ID=您的USER_ID
```

### 3. 在 Roo Code 中配置 MCP Server

1. 点击 VS Code 侧边栏的 Roo Code 图标。
2. 点击顶部的齿轮图标（Settings）。
3. 找到 "MCP Servers" 配置区域（或点击 "Edit MCP Settings" 打开 `cline_mcp_settings.json`）。
4. 将以下配置添加到 `mcpServers` 对象中：

```json
{
  "mcpServers": {
    "zotero": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-zotero"
      ],
      "env": {
        "ZOTERO_API_KEY": "您的API_KEY",
        "ZOTERO_USER_ID": "您的USER_ID"
      }
    }
  }
}
```
*(注意：请将上述 JSON 中的中文替换为您实际的 Key 和 ID。如果您已经在系统环境变量中设置了它们，可以省略 `env` 块。)*

### 4. 使用方法

配置完成后，您可以在与 AI 的对话中直接使用自然语言查询文献，例如：

- "帮我搜索 Zotero 中关于 'Institutional Economics' 的最新文献。"
- "列出我 Zotero 库中标签为 '核心文献' 的所有条目。"
- "获取这篇论文的摘要和附件路径。"

## 进阶：结合 MinerU 的自动化工作流

当 MCP 配置完成后，您可以让 AI 执行复合任务：
1. "在 Zotero 中找到标题包含 'Keynes' 的文献。"
2. "获取它的 PDF 附件路径。"
3. "调用 `Integration/MinerU/Processing_Scripts/parse_single.py` 解析该 PDF。"
4. "根据解析出的 Markdown，在 Obsidian 中生成一篇读书笔记。"