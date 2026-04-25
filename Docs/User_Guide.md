# 经济学学术史研究项目使用指南

## 快速开始

本指南将帮助您快速上手使用本研究项目的各项功能。

## 目录

1. [项目概述](#项目概述)
2. [环境配置](#环境配置)
3. [文献管理工作流](#文献管理工作流)
4. [知识图谱构建](#知识图谱构建)
5. [AI辅助分析](#ai辅助分析)
6. [协作与版本控制](#协作与版本控制)
7. [常见问题](#常见问题)

## 项目概述

本项目是一个集成化的学术研究工作平台，整合了：
- 文献管理（Zotero）
- 知识库（Obsidian）
- 文献网络（ResearchRabbit）
- PDF解析（MinerU）
- AI辅助分析
- 版本控制（Git）

## 环境配置

### 必需软件

1. **Zotero** - 安装路径：`D:\Program Files (x86)\Zotero`
2. **Obsidian** - 安装路径：`D:\Program Files (x86)\Obsidian`
3. **MinerU** - Python包，用于PDF解析
4. **Git** - 版本控制
5. **Python 3.8+** - 运行自动化脚本

### 初始配置步骤

#### 1. MinerU配置

```bash
# 安装MinerU
pip install magic-pdf[full]

# 配置环境变量
# 在项目根目录创建 .env 文件
MINERU_OUTPUT_DIR=./Literature/Parsed
```

#### 2. Zotero配置

- 打开Zotero设置
- 设置数据目录链接到项目的 [`Literature/PDFs`](../Literature/PDFs)
- 安装Better BibTeX插件
- 配置自动导出到 [`Integration/Zotero/Export_Templates`](../Integration/Zotero/Export_Templates)

#### 3. Obsidian配置

推荐安装以下插件：

- **Zotero Integration**：连接Zotero文献库
- **Dataview**：数据查询和展示
- **Graph Analysis**：知识图谱分析
- **Templater**：模板自动化
- **Advanced Tables**：表格编辑

配置Vault路径指向项目根目录。

#### 4. Git配置

```bash
# 初始化Git仓库
git init

# 配置用户信息
git config user.name "你的名字"
git config user.email "你的邮箱"

# 添加远程仓库（可选）
git remote add origin <你的仓库地址>
```

## 文献管理工作流

### 标准流程

```mermaid
graph LR
    A[获取PDF] --> B[添加到Zotero]
    B --> C[MinerU自动解析]
    C --> D[生成Markdown笔记]
    D --> E[Obsidian整理]
    E --> F[ResearchRabbit关联]
```

### 详细步骤

#### 1. 添加新文献

```bash
# 将PDF文件放入对应目录
Literature/PDFs/By_Topic/[主题名]/文献.pdf
```

#### 2. Zotero导入

- 在Zotero中右键 → 添加附件
- 自动提取元数据
- 添加标签和分类

#### 3. MinerU解析

```bash
# 运行解析脚本
python Scripts/Data_Processing/parse_pdf.py --input "Literature/PDFs/By_Topic/主题名/文献.pdf"
```

输出：
- Markdown格式：[`Literature/Parsed/Markdown/`](../Literature/Parsed/Markdown/)
- 结构化数据：[`Literature/Parsed/Structured/`](../Literature/Parsed/Structured/)

#### 4. Obsidian笔记

使用模板创建文献笔记：
- 打开Obsidian
- 使用Templater插件
- 选择"Literature Note"模板
- 自动填充文献信息

#### 5. 添加标注

在 [`Literature/Annotations/`](../Literature/Annotations/) 目录下创建对应的标注文件。

## 知识图谱构建

### 概念网络

#### 手动构建

在Obsidian中使用双向链接：

```markdown
[[经济学家名字]] 提出了 [[理论概念]]，影响了 [[后续研究]]
```

#### 自动提取

```bash
# 运行概念提取脚本
python Scripts/Data_Processing/extract_concepts.py --source "Literature/Parsed/Markdown/"
```

### 引用网络

#### 使用ResearchRabbit

1. 导出Zotero集合
2. 导入到ResearchRabbit
3. 生成引用网络
4. 导出数据到 [`Knowledge_Graph/Networks/Citation_Networks/`](../Knowledge_Graph/Networks/Citation_Networks/)

#### 可视化

```bash
# 生成Mermaid图表
python Scripts/Data_Processing/generate_network_graph.py --type citation
```

### 时间线构建

使用AI辅助生成学术发展时间线：

```markdown
# 在AI_Tools/Prompts/Timeline_Building/中使用相应prompt
```

## AI辅助分析

### Prompt管理

所有Prompts存储在 [`AI_Tools/Prompts/`](../AI_Tools/Prompts/) 目录下，按功能分类：

- **文献分析**：快速理解文献核心内容
- **摘要生成**：自动生成文献摘要
- **概念提取**：识别关键概念和术语
- **时间线构建**：构建学术发展脉络

### 使用示例

#### 文献快速解读

```
使用Prompt: AI_Tools/Prompts/Literature_Analysis/quick_analysis.md

输入：文献的Markdown文本
输出：
- 核心论点
- 主要贡献
- 研究方法
- 关键概念
- 相关文献
```

#### 概念网络生成

```
使用Prompt: AI_Tools/Prompts/Concept_Extraction/network_generation.md

输入：多篇文献的概念列表
输出：概念关系网络（Mermaid格式）
```

### Skills管理

自定义Skills存储在 [`AI_Tools/Skills/`](../AI_Tools/Skills/) 目录下。

创建新Skill：

1. 在对应子目录创建 `.md` 文件
2. 定义Skill的输入、处理逻辑和输出
3. 在 [`AI_Tools/Workflows/`](../AI_Tools/Workflows/) 中引用

## 协作与版本控制

### 日常工作流

#### 1. 开始工作

```bash
# 拉取最新更改
git pull origin main

# 创建新分支（如果需要）
git checkout -b feature/新功能名称
```

#### 2. 记录想法

在 [`Collaboration/Ideas/`](../Collaboration/Ideas/) 目录下创建新文件：

```markdown
# 想法标题
日期：2026-04-25
标签：#经济思想史 #方法论

## 核心想法
...

## 相关文献
- [[文献1]]
- [[文献2]]

## 下一步
- [ ] 查找更多相关文献
- [ ] 验证假设
```

#### 3. 过程文档

在 [`Collaboration/Process_Docs/`](../Collaboration/Process_Docs/) 记录：

- 会议笔记
- 进度报告
- 决策日志

#### 4. 提交更改

```bash
# 查看更改
git status

# 添加文件
git add .

# 提交（使用规范的提交信息）
git commit -m "feat: 添加新的文献分析功能"

# 推送到远程
git push origin feature/新功能名称
```

### 提交信息规范

- `feat`: 新功能
- `docs`: 文档更新
- `refactor`: 代码重构
- `data`: 数据更新
- `analysis`: 分析结果
- `fix`: 修复问题

### 协作最佳实践

1. **每日同步**：每天开始和结束工作时同步代码
2. **及时提交**：完成一个小任务就提交一次
3. **清晰描述**：提交信息要清晰描述做了什么
4. **分支管理**：大功能使用独立分支开发
5. **文档先行**：重要决策先写文档再实施

## 常见问题

### Q1: MinerU解析失败怎么办？

**A**: 检查以下几点：
- PDF文件是否损坏
- 文件路径是否包含中文或特殊字符
- MinerU版本是否最新
- 查看错误日志：`logs/mineru_errors.log`

### Q2: Zotero无法同步怎么办？

**A**: 
- 检查网络连接
- 验证Zotero账户状态
- 检查存储空间是否充足
- 尝试手动同步

### Q3: Obsidian图谱显示不完整？

**A**:
- 检查文件是否都在Vault目录下
- 确认双向链接语法正确
- 重建图谱缓存：设置 → 文件与链接 → 重建图谱

### Q4: Git冲突如何解决？

**A**:
```bash
# 查看冲突文件
git status

# 手动编辑冲突文件，解决冲突标记

# 标记为已解决
git add <冲突文件>

# 完成合并
git commit
```

### Q5: 如何备份项目？

**A**:
```bash
# 使用备份脚本
python Scripts/Backup/backup_project.py

# 或手动备份
# 1. 推送到远程Git仓库
# 2. 导出Zotero库
# 3. 备份Obsidian Vault
```

## 进阶使用

### 自定义工作流

在 [`AI_Tools/Workflows/Custom_Workflows/`](../AI_Tools/Workflows/Custom_Workflows/) 创建自定义工作流：

```yaml
name: 自定义文献分析流程
steps:
  - name: PDF解析
    tool: MinerU
    input: PDF文件路径
    output: Markdown文件
  
  - name: 概念提取
    tool: AI分析
    prompt: concept_extraction.md
    input: 上一步的Markdown
    output: 概念列表
  
  - name: 网络生成
    tool: 图谱生成
    input: 概念列表
    output: Mermaid图表
```

### 批量处理

```bash
# 批量解析PDF
python Scripts/Data_Processing/batch_parse.py --dir "Literature/PDFs/By_Topic/新古典经济学"

# 批量生成笔记
python Scripts/Data_Processing/batch_generate_notes.py --source "Literature/Parsed/Markdown/"
```

## 获取帮助

- 查看项目文档：[`Docs/`](../Docs/) 目录
- 查看工作流指南：[`Docs/Workflow_Guide.md`](./Workflow_Guide.md)
- 查看集成指南：[`Docs/Integration_Guide.md`](./Integration_Guide.md)
- 提交Issue到Git仓库

## 更新日志

查看 [`Collaboration/Incremental_Updates/Change_Logs/`](../Collaboration/Incremental_Updates/Change_Logs/) 了解项目最新变化。
