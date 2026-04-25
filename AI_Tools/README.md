# AI Prompts 和 Skills 管理系统

## 概述

本系统用于管理和组织所有AI辅助研究的Prompts和Skills，确保高效、可复用的AI工作流。

## Prompts库结构

```
AI_Tools/Prompts/
├── Literature_Analysis/      # 文献分析
├── Summary_Generation/        # 摘要生成
├── Concept_Extraction/        # 概念提取
└── Timeline_Building/         # 时间线构建
```

## 核心Prompts

### 1. 文献快速分析

**文件**: [`AI_Tools/Prompts/Literature_Analysis/quick_analysis.md`](quick_analysis.md)

```markdown
# 文献快速分析Prompt

## 任务
对提供的学术文献进行快速分析，提取核心信息。

## 输入
- 文献的Markdown文本或PDF解析结果

## 输出格式

### 核心论点
[用1-2句话概括文献的主要论点]

### 主要贡献
1. [贡献1]
2. [贡献2]
3. [贡献3]

### 研究方法
- 方法类型：[理论/实证/混合]
- 具体方法：[详细描述]
- 数据来源：[如适用]

### 关键概念
- [[概念1]]：[简短定义]
- [[概念2]]：[简短定义]
- [[概念3]]：[简短定义]

### 理论框架
[描述文献使用的理论框架]

### 主要发现
1. [发现1]
2. [发现2]
3. [发现3]

### 局限性
- [局限1]
- [局限2]

### 相关文献
- [[文献1]]：[关系说明]
- [[文献2]]：[关系说明]

### 研究启示
[对当前研究的启示和可能的应用]

## 使用示例

**输入**：
```
[文献Markdown文本]
```

**输出**：
[按上述格式输出的分析结果]
```

### 2. 概念提取与关联

**文件**: [`AI_Tools/Prompts/Concept_Extraction/extract_and_link.md`](extract_and_link.md)

```markdown
# 概念提取与关联Prompt

## 任务
从文献中提取关键概念，并识别概念之间的关系。

## 输入
- 单篇或多篇文献的文本

## 输出格式

### 概念列表
```json
{
  "concepts": [
    {
      "name": "概念名称",
      "definition": "概念定义",
      "category": "概念类别",
      "importance": "high/medium/low",
      "first_appearance": "首次出现的文献"
    }
  ]
}
```

### 概念关系
```json
{
  "relationships": [
    {
      "source": "概念A",
      "target": "概念B",
      "type": "影响/包含/对立/发展",
      "strength": "strong/medium/weak",
      "description": "关系描述"
    }
  ]
}
```

### 概念网络图
```mermaid
graph TD
    A[概念A] -->|影响| B[概念B]
    B -->|发展为| C[概念C]
    A -->|对立| D[概念D]
```

## 分析维度

1. **概念层次**：识别核心概念、次级概念、支持概念
2. **时间演变**：追踪概念的历史发展
3. **学派归属**：识别概念所属的学术流派
4. **跨学科联系**：发现与其他学科的联系

## 使用示例

**输入**：
```
[文献文本]
```

**输出**：
[JSON格式的概念和关系数据]
```

### 3. 学术时间线生成

**文件**: [`AI_Tools/Prompts/Timeline_Building/generate_timeline.md`](generate_timeline.md)

```markdown
# 学术时间线生成Prompt

## 任务
基于文献集合生成学术思想发展的时间线。

## 输入
- 主题名称
- 相关文献列表（含年份、作者、核心观点）
- 时间范围

## 输出格式

### 时间线Markdown

```markdown
# [主题]学术发展时间线

## 萌芽期（[年份]-[年份]）

### [年份]：[里程碑事件]
- **关键人物**：[[学者名]]
- **核心文献**：[[文献标题]]
- **主要贡献**：[描述]
- **影响**：[描述]

## 发展期（[年份]-[年份]）

### [年份]：[里程碑事件]
...

## 成熟期（[年份]-[年份]）

### [年份]：[里程碑事件]
...

## 转折点分析

1. **[转折点1]**（[年份]）
   - 背景：
   - 变化：
   - 影响：

2. **[转折点2]**（[年份]）
   ...
```

### 可视化时间轴

```mermaid
timeline
    title [主题]发展历程
    [年份] : [事件1]
    [年份] : [事件2]
    [年份] : [事件3]
```

### 学派演变图

```mermaid
graph LR
    A[古典学派] --> B[新古典学派]
    A --> C[历史学派]
    B --> D[凯恩斯学派]
    B --> E[新自由主义]
```

## 分析要点

1. **关键节点**：识别重要的理论突破
2. **连续性**：追踪思想的传承
3. **断裂点**：识别范式转换
4. **并行发展**：注意同时期的不同流派

## 使用示例

**输入**：
```
主题：边际革命
文献列表：
- Jevons (1871) Theory of Political Economy
- Menger (1871) Principles of Economics
- Walras (1874) Elements of Pure Economics
时间范围：1850-1900
```

**输出**：
[完整的时间线文档]
```

### 4. 文献综述生成

**文件**: [`AI_Tools/Prompts/Summary_Generation/literature_review.md`](literature_review.md)

```markdown
# 文献综述生成Prompt

## 任务
基于多篇文献生成结构化的文献综述。

## 输入
- 研究主题
- 文献列表（含摘要和核心观点）
- 综述角度（历史发展/理论对比/方法论/实证研究）

## 输出格式

```markdown
# [主题]文献综述

## 引言
[研究背景和综述目的]

## 理论基础

### 核心理论
[主要理论框架的介绍]

### 概念界定
- **[概念1]**：[定义和讨论]
- **[概念2]**：[定义和讨论]

## 文献回顾

### [维度1]
#### [子主题1.1]
- [[文献1]]认为...
- [[文献2]]则指出...
- [[文献3]]进一步发展...

**小结**：[对该子主题的总结]

#### [子主题1.2]
...

### [维度2]
...

## 研究方法综述

### 理论研究
[总结理论研究的方法和贡献]

### 实证研究
[总结实证研究的方法和发现]

## 研究缺口

1. **[缺口1]**
   - 现状：
   - 问题：
   - 机会：

2. **[缺口2]**
   ...

## 未来研究方向

1. [方向1]
2. [方向2]
3. [方向3]

## 结论
[综述总结]

## 参考文献
[按格式列出所有引用文献]
```

## 质量标准

1. **全面性**：覆盖主要文献和观点
2. **批判性**：不仅总结，还要评价
3. **结构性**：逻辑清晰，层次分明
4. **前瞻性**：指出研究方向

## 使用示例

**输入**：
```
主题：新古典经济学的微观基础
文献列表：[20篇核心文献]
综述角度：理论发展
```

**输出**：
[完整的文献综述文档]
```

## Skills管理

### Skill定义格式

每个Skill包含：
1. **名称和描述**
2. **输入要求**
3. **处理步骤**
4. **输出格式**
5. **使用示例**

### 示例Skill：PDF批量处理

**文件**: [`AI_Tools/Skills/PDF_Processing/batch_process.md`](batch_process.md)

```markdown
# Skill: PDF批量处理

## 描述
批量处理PDF文件，包括解析、元数据提取、笔记生成。

## 输入
- PDF文件目录路径
- 处理选项（解析/提取/生成笔记）

## 处理步骤

1. **扫描目录**
   ```python
   pdf_files = scan_directory(input_dir, "*.pdf")
   ```

2. **批量解析**
   ```python
   for pdf in pdf_files:
       parse_pdf(pdf, output_dir)
   ```

3. **提取元数据**
   ```python
   for pdf in pdf_files:
       metadata = extract_metadata(pdf)
       save_metadata(metadata)
   ```

4. **生成笔记**
   ```python
   for pdf in pdf_files:
       generate_note(pdf, template)
   ```

## 输出
- 解析后的Markdown文件
- 元数据JSON文件
- Obsidian笔记文件

## 使用示例

```bash
python Skills/PDF_Processing/batch_process.py \
  --input "Literature/PDFs/By_Topic/新古典经济学" \
  --output "Literature/Parsed" \
  --generate-notes
```

## 配置选项

```yaml
batch_processing:
  parallel: true
  max_workers: 4
  skip_existing: true
  error_handling: continue
```
```

## Prompt工程最佳实践

### 1. 结构化输出

始终要求AI以结构化格式输出：
- Markdown标题层次
- JSON数据格式
- 表格形式
- 列表形式

### 2. 示例驱动

在Prompt中包含输入输出示例：
```markdown
## 示例

**输入**：
[具体示例]

**期望输出**：
[具体示例]
```

### 3. 约束条件

明确指定约束：
- 输出长度限制
- 格式要求
- 必需字段
- 禁止内容

### 4. 迭代优化

记录Prompt使用效果：
```markdown
## 版本历史

### v1.0 (2026-04-25)
- 初始版本
- 问题：输出过于简略

### v1.1 (2026-04-26)
- 增加详细程度要求
- 改进：输出质量提升

### v1.2 (2026-04-27)
- 添加示例
- 改进：格式更规范
```

## Prompt模板

### 通用模板

```markdown
# [Prompt名称]

## 版本
v[版本号] - [日期]

## 任务描述
[清晰描述任务目标]

## 输入要求
- [输入1]：[说明]
- [输入2]：[说明]

## 输出格式
```
[具体格式示例]
```

## 处理指南
1. [步骤1]
2. [步骤2]
3. [步骤3]

## 质量标准
- [标准1]
- [标准2]

## 示例

### 示例1
**输入**：
```
[示例输入]
```

**输出**：
```
[示例输出]
```

## 注意事项
- [注意1]
- [注意2]

## 版本历史
- v1.0 (日期)：初始版本
```

## 使用工作流

### 1. 选择Prompt

```bash
# 列出所有可用Prompts
ls AI_Tools/Prompts/*/

# 查看Prompt内容
cat AI_Tools/Prompts/Literature_Analysis/quick_analysis.md
```

### 2. 准备输入

```bash
# 准备文献文本
cat Literature/Parsed/Markdown/paper.md > input.txt
```

### 3. 执行AI任务

使用AI助手，提供：
- Prompt内容
- 输入数据
- 输出要求

### 4. 保存结果

```bash
# 保存AI输出
echo "[AI输出]" > output.md

# 移动到项目位置
mv output.md Projects/Active_Projects/[项目名]/Analysis/
```

### 5. 评估和优化

记录使用效果，必要时优化Prompt。

## Prompt库管理

### 添加新Prompt

1. 确定Prompt类别
2. 创建Markdown文件
3. 按模板编写内容
4. 添加示例
5. 测试验证
6. 提交到Git

### 版本控制

```bash
# 提交新Prompt
git add AI_Tools/Prompts/[类别]/[名称].md
git commit -m "feat: 添加[名称]Prompt"

# 更新现有Prompt
git add AI_Tools/Prompts/[类别]/[名称].md
git commit -m "refactor: 优化[名称]Prompt v1.1"
```

### 共享和协作

- 在团队中分享有效的Prompts
- 收集使用反馈
- 持续迭代改进
- 建立Prompt评分系统

## 高级技巧

### 1. 链式Prompts

将复杂任务分解为多个Prompt：

```
文献 → [Prompt1: 快速分析] → 核心信息
     → [Prompt2: 概念提取] → 概念列表
     → [Prompt3: 关系识别] → 概念网络
```

### 2. 上下文管理

为AI提供充足上下文：
- 研究背景
- 已有知识
- 特定术语定义
- 期望的详细程度

### 3. 输出验证

建立验证机制：
- 格式检查
- 完整性检查
- 一致性检查
- 人工审核

### 4. 性能监控

跟踪Prompt性能：
```markdown
## 性能指标

- 成功率：95%
- 平均处理时间：2分钟
- 输出质量评分：4.5/5
- 需要人工修正：10%
```

## 资源

### 推荐阅读
- Prompt Engineering Guide
- OpenAI Best Practices
- Anthropic Prompt Library

### 工具
- Prompt测试工具
- 输出格式验证器
- 版本对比工具

### 社区
- 分享Prompt库
- 讨论优化策略
- 交流使用经验
