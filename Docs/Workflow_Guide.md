# 工作流程指南

## 核心工作流程详解

本指南详细说明各类研究任务的标准工作流程。

## 目录

1. [文献处理标准流程](#文献处理标准流程)
2. [知识图谱构建流程](#知识图谱构建流程)
3. [研究项目启动流程](#研究项目启动流程)
4. [AI辅助分析流程](#ai辅助分析流程)
5. [协作与同步流程](#协作与同步流程)

## 文献处理标准流程

### 流程图

```mermaid
graph TD
    A[获取PDF文献] --> B[分类存储]
    B --> C[Zotero导入]
    C --> D[MinerU解析]
    D --> E[质量检查]
    E --> F{解析质量}
    F -->|良好| G[生成Obsidian笔记]
    F -->|需改进| H[手动补充]
    H --> G
    G --> I[添加标注]
    I --> J[ResearchRabbit关联]
    J --> K[更新知识图谱]
```

### 详细步骤

#### 步骤1：文献获取与分类

**操作**：
```bash
# 按主题分类
Literature/PDFs/By_Topic/[主题名]/文献.pdf

# 按作者分类
Literature/PDFs/By_Author/[作者姓氏]/文献.pdf

# 按时期分类
Literature/PDFs/By_Period/[年代]/文献.pdf
```

**最佳实践**：
- 文件命名规范：`作者_年份_标题关键词.pdf`
- 例如：`Smith_1776_WealthOfNations.pdf`
- 避免中文文件名（MinerU兼容性）

#### 步骤2：Zotero导入

**操作**：
1. 打开Zotero
2. 文件 → 导入 → 选择PDF
3. 自动提取元数据
4. 手动补充缺失信息

**元数据检查清单**：
- [ ] 作者姓名
- [ ] 发表年份
- [ ] 标题
- [ ] 期刊/出版社
- [ ] DOI/ISBN
- [ ] 关键词标签

#### 步骤3：MinerU自动解析

**操作**：
```bash
# 单个文件解析
python Scripts/Data_Processing/parse_pdf.py \
  --input "Literature/PDFs/By_Topic/主题/文献.pdf" \
  --output-format markdown

# 批量解析
python Scripts/Data_Processing/batch_parse.py \
  --dir "Literature/PDFs/By_Topic/主题/" \
  --recursive
```

**输出检查**：
- Markdown文件：[`Literature/Parsed/Markdown/`](../Literature/Parsed/Markdown/)
- 结构化数据：[`Literature/Parsed/Structured/`](../Literature/Parsed/Structured/)
- 检查图表是否正确提取
- 检查公式是否正确转换

#### 步骤4：生成Obsidian笔记

**使用模板**：
```markdown
---
title: {{title}}
authors: {{authors}}
year: {{year}}
tags: [{{tags}}]
zotero_key: {{zotero_key}}
---

# {{title}}

## 基本信息
- 作者：{{authors}}
- 年份：{{year}}
- 来源：{{source}}

## 核心论点

## 研究方法

## 主要贡献

## 关键概念
- [[概念1]]
- [[概念2]]

## 相关文献
- [[文献1]]
- [[文献2]]

## 个人思考

## 引用
```

**操作**：
1. 在Obsidian中按 `Ctrl+P`
2. 选择 "Templater: Create new note from template"
3. 选择 "Literature Note" 模板
4. 自动填充Zotero数据

#### 步骤5：添加标注和笔记

**标注类型**：
- **重要论点**：用 `==高亮==` 标记
- **关键概念**：用 `[[双链]]` 标记
- **个人思考**：用 `> 引用块` 标记
- **待查证**：用 `- [ ] 任务` 标记

**存储位置**：
- 文献笔记：Obsidian Vault
- 详细标注：[`Literature/Annotations/`](../Literature/Annotations/)

#### 步骤6：ResearchRabbit关联

**操作**：
1. 导出Zotero集合（BibTeX格式）
2. 导入到ResearchRabbit
3. 查看引用网络
4. 发现相关文献
5. 导出网络数据

**数据存储**：
```
Knowledge_Graph/Networks/Citation_Networks/
├── [主题名]_network.json
└── [主题名]_visualization.html
```

## 知识图谱构建流程

### 概念网络构建

```mermaid
graph LR
    A[文献阅读] --> B[概念识别]
    B --> C[概念定义]
    C --> D[建立链接]
    D --> E[网络可视化]
    E --> F[分析中心节点]
    F --> G[识别研究缺口]
```

#### 手动构建步骤

**1. 概念识别**
- 阅读文献时标记关键概念
- 使用统一的概念命名规范
- 创建概念页面：`Knowledge_Graph/Concepts/[概念名].md`

**2. 建立链接**
```markdown
# 边际效用理论

## 定义
...

## 相关概念
- [[效用]]
- [[边际分析]]
- [[消费者选择理论]]

## 提出者
- [[威廉·杰文斯]]
- [[卡尔·门格尔]]
- [[莱昂·瓦尔拉斯]]

## 历史发展
- 1871年：[[边际革命]]
- 1890年代：[[新古典经济学]]形成

## 相关文献
- [[Jevons_1871_TheoryOfPoliticalEconomy]]
- [[Menger_1871_PrinciplesOfEconomics]]
```

**3. 网络可视化**
```bash
# 生成概念网络图
python Scripts/Data_Processing/generate_concept_network.py \
  --source "Knowledge_Graph/Concepts/" \
  --output "Knowledge_Graph/Visualizations/Mermaid/concept_network.md"
```

#### AI辅助构建

**使用Prompt**：
```
位置：AI_Tools/Prompts/Concept_Extraction/extract_and_link.md

输入：文献Markdown文本
输出：
- 概念列表
- 概念定义
- 概念关系（JSON格式）
```

**批量处理**：
```bash
python Scripts/Data_Processing/ai_concept_extraction.py \
  --input-dir "Literature/Parsed/Markdown/" \
  --output-dir "Knowledge_Graph/Concepts/" \
  --use-ai
```

### 作者网络构建

**数据来源**：
- Zotero文献库
- ResearchRabbit引用数据
- 手动补充的合作关系

**生成网络**：
```bash
python Scripts/Data_Processing/generate_author_network.py \
  --zotero-export "Integration/Zotero/Export_Templates/authors.json" \
  --output "Knowledge_Graph/Networks/Author_Networks/"
```

### 时间线构建

**流程**：
1. 收集关键事件和文献
2. 按时间排序
3. 识别重要转折点
4. 生成可视化时间线

**使用AI辅助**：
```
Prompt位置：AI_Tools/Prompts/Timeline_Building/generate_timeline.md

输入：
- 主题名称
- 相关文献列表
- 时间范围

输出：
- Markdown格式时间线
- Mermaid时间轴图表
```

## 研究项目启动流程

### 项目创建

```mermaid
graph TD
    A[确定研究主题] --> B[创建项目目录]
    B --> C[定义研究问题]
    C --> D[文献检索]
    D --> E[构建初步框架]
    E --> F[制定研究计划]
    F --> G[开始研究]
```

#### 步骤1：使用项目模板

**操作**：
```bash
# 复制模板
cp -r Projects/Project_Template Projects/Active_Projects/[项目名称]

# 或使用脚本
python Scripts/Utilities/create_project.py --name "新古典经济学思想史研究"
```

**项目结构**：
```
Projects/Active_Projects/[项目名称]/
├── README.md                 # 项目概述
├── Research_Questions.md     # 研究问题
├── Literature/              # 项目文献
│   ├── Core_Papers/        # 核心文献
│   ├── Supporting/         # 支持文献
│   └── To_Read/           # 待读文献
├── Notes/                   # 项目笔记
│   ├── Reading_Notes/      # 阅读笔记
│   ├── Meeting_Notes/      # 会议记录
│   └── Ideas/             # 想法记录
├── Analysis/                # 分析结果
│   ├── Data/              # 数据文件
│   ├── Scripts/           # 分析脚本
│   └── Results/           # 结果输出
└── Outputs/                 # 成果输出
    ├── Drafts/            # 草稿
    ├── Figures/           # 图表
    └── Final/             # 最终版本
```

#### 步骤2：定义研究问题

**模板**：
```markdown
# 研究问题

## 核心问题
[主要研究问题]

## 子问题
1. [子问题1]
2. [子问题2]
3. [子问题3]

## 研究意义
- 理论意义：
- 实践意义：

## 预期贡献
- 
- 

## 研究范围
- 时间范围：
- 地域范围：
- 学派范围：

## 研究方法
- 
- 
```

#### 步骤3：文献检索策略

**检索渠道**：
- Google Scholar
- JSTOR
- EconLit
- 各大学术出版社数据库

**检索策略**：
```markdown
# 文献检索计划

## 关键词
- 主要关键词：
- 次要关键词：
- 相关术语：

## 检索式
- 
- 

## 筛选标准
- 纳入标准：
- 排除标准：

## 目标数量
- 核心文献：20-30篇
- 支持文献：50-100篇
```

#### 步骤4：制定研究计划

**使用甘特图**：
```mermaid
gantt
    title 研究项目时间表
    dateFormat  YYYY-MM-DD
    section 文献综述
    文献检索           :2026-05-01, 14d
    文献阅读           :2026-05-08, 30d
    综述撰写           :2026-06-01, 21d
    section 数据分析
    数据收集           :2026-06-15, 14d
    数据处理           :2026-06-22, 14d
    结果分析           :2026-07-01, 21d
    section 论文撰写
    初稿撰写           :2026-07-15, 30d
    修改完善           :2026-08-15, 21d
    最终定稿           :2026-09-01, 14d
```

## AI辅助分析流程

### 文献快速解读

**标准流程**：

1. **输入准备**
```bash
# 确保文献已解析为Markdown
ls Literature/Parsed/Markdown/[文献名].md
```

2. **使用AI Prompt**
```
Prompt: AI_Tools/Prompts/Literature_Analysis/quick_analysis.md

任务：快速解读文献核心内容

输入：文献Markdown文本

输出格式：
# 文献快速解读

## 核心论点
- 

## 主要贡献
- 

## 研究方法
- 

## 关键概念
- 

## 理论框架
- 

## 实证证据
- 

## 局限性
- 

## 相关文献
- 

## 研究启示
- 
```

3. **结果整理**
- 保存到项目笔记
- 更新知识图谱
- 标记待深入研究的点

### 概念提取与关联

**批量处理流程**：

```bash
# 1. 批量提取概念
python Scripts/Data_Processing/batch_concept_extraction.py \
  --input-dir "Projects/Active_Projects/[项目名]/Literature/" \
  --output "Projects/Active_Projects/[项目名]/Analysis/concepts.json"

# 2. 生成概念网络
python Scripts/Data_Processing/generate_concept_network.py \
  --input "Projects/Active_Projects/[项目名]/Analysis/concepts.json" \
  --output "Projects/Active_Projects/[项目名]/Analysis/concept_network.md"

# 3. 可视化
python Scripts/Data_Processing/visualize_network.py \
  --input "Projects/Active_Projects/[项目名]/Analysis/concept_network.md" \
  --format mermaid
```

### 学术脉络生成

**AI辅助流程**：

```
Prompt: AI_Tools/Prompts/Timeline_Building/academic_lineage.md

输入：
- 主题：[研究主题]
- 文献列表：[已阅读的文献]
- 时间范围：[起始年份-结束年份]

输出：
1. 时间线Markdown
2. 关键转折点分析
3. 学派演变图
4. 重要人物关系网
```

## 协作与同步流程

### 日常工作流

**每日开始**：
```bash
# 1. 同步远程更新
git pull origin main

# 2. 查看今日任务
cat Collaboration/Process_Docs/Daily_Tasks/$(date +%Y-%m-%d).md

# 3. 创建工作分支（如需要）
git checkout -b work/$(date +%Y-%m-%d)
```

**工作中**：
```bash
# 定期保存工作
git add .
git commit -m "work: 阶段性保存 - $(date +%H:%M)"

# 记录想法
echo "## $(date +%H:%M) - 想法标题\n内容..." >> Collaboration/Ideas/$(date +%Y-%m-%d)_ideas.md
```

**每日结束**：
```bash
# 1. 整理今日工作
python Scripts/Utilities/generate_daily_summary.py

# 2. 提交所有更改
git add .
git commit -m "docs: 每日工作总结 $(date +%Y-%m-%d)"

# 3. 推送到远程
git push origin main

# 4. 备份（可选）
python Scripts/Backup/backup_project.py
```

### 跨设备同步

**设备A → 设备B**：

```bash
# 设备A：推送更改
git add .
git commit -m "sync: 从设备A同步"
git push origin main

# 设备B：拉取更改
git pull origin main

# 解决冲突（如有）
git status
# 手动编辑冲突文件
git add <冲突文件>
git commit -m "merge: 解决同步冲突"
```

### 多人协作

**协作流程**：

```mermaid
graph LR
    A[个人分支开发] --> B[提交到个人分支]
    B --> C[创建Pull Request]
    C --> D[代码审查]
    D --> E{审查通过?}
    E -->|是| F[合并到主分支]
    E -->|否| G[修改后重新提交]
    G --> D
```

**分支策略**：
```bash
# 创建功能分支
git checkout -b feature/文献网络分析

# 开发并提交
git add .
git commit -m "feat: 添加文献网络分析功能"

# 推送到远程
git push origin feature/文献网络分析

# 在GitHub/GitLab创建Pull Request
# 等待审查和合并
```

### 冲突解决

**常见冲突场景**：

1. **文档冲突**
```bash
# 查看冲突
git diff

# 手动编辑，保留需要的内容
# 删除冲突标记：<<<<<<<, =======, >>>>>>>

# 标记为已解决
git add <文件>
git commit
```

2. **数据文件冲突**
```bash
# 使用本地版本
git checkout --ours <文件>

# 或使用远程版本
git checkout --theirs <文件>

# 提交选择
git add <文件>
git commit
```

## 最佳实践总结

### 文献管理
- ✅ 及时导入新文献
- ✅ 保持分类清晰
- ✅ 定期备份Zotero库
- ✅ 使用统一的标签体系

### 知识图谱
- ✅ 概念命名规范化
- ✅ 及时更新链接
- ✅ 定期检查孤立节点
- ✅ 可视化验证网络结构

### AI使用
- ✅ 保存有效的Prompts
- ✅ 记录AI输出质量
- ✅ 人工验证关键结果
- ✅ 迭代优化Prompts

### 版本控制
- ✅ 频繁提交小更改
- ✅ 写清晰的提交信息
- ✅ 定期推送到远程
- ✅ 重要节点打标签

### 协作
- ✅ 及时同步更新
- ✅ 清晰记录决策
- ✅ 保持沟通透明
- ✅ 尊重他人工作

## 故障排除

### 常见问题快速解决

**MinerU解析失败**：
```bash
# 检查日志
cat logs/mineru_errors.log

# 尝试手动解析
python -m magic_pdf.cli --input <PDF路径> --output <输出路径>
```

**Git同步问题**：
```bash
# 强制拉取（谨慎使用）
git fetch origin
git reset --hard origin/main

# 或创建备份后重新克隆
```

**Obsidian链接失效**：
```bash
# 重建索引
# Obsidian设置 → 文件与链接 → 重建索引

# 或使用脚本修复
python Scripts/Utilities/fix_obsidian_links.py
```

## 进阶技巧

### 自动化工作流

创建自定义自动化脚本：

```python
# Scripts/Utilities/auto_workflow.py
# 自动执行：PDF解析 → 笔记生成 → 概念提取 → 网络更新
```

### 批量操作

```bash
# 批量重命名文件
python Scripts/Utilities/batch_rename.py --pattern "[作者]_[年份]_[标题]"

# 批量更新元数据
python Scripts/Utilities/batch_update_metadata.py --source Zotero
```

### 性能优化

- 大文件使用Git LFS
- 定期清理临时文件
- 压缩历史图片
- 优化数据库索引
