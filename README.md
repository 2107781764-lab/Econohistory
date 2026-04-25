# 项目README

## 经济学学术史研究项目

这是一个集成化的学术研究工作平台，专注于经济学学术史研究，整合了文献管理、知识图谱构建、AI辅助分析和跨平台协作功能。

## 🎯 项目目标

1. **文献管理**：大量分章节的文献管理和PDF读取
2. **知识图谱**：生成学术脉络联系和可视化脉络图
3. **AI辅助**：快速解读和梳理文献
4. **协作管理**：完善的Git库建立、过程日志管理和跨平台协作

## 📁 项目结构

```
学术史研究/
├── Literature/              # 文献库
│   ├── PDFs/               # PDF原始文件
│   ├── Parsed/             # 解析后的文件
│   └── Annotations/        # 文献标注
├── Knowledge_Graph/         # 知识图谱
│   ├── Networks/           # 学术网络数据
│   ├── Visualizations/     # 可视化图表
│   └── Analysis/           # 网络分析结果
├── AI_Tools/                # AI工具集
│   ├── Prompts/            # Prompt工程
│   ├── Skills/             # 自定义Skills
│   └── Workflows/          # 工作流配置
├── Integration/             # 软件集成配置
│   ├── Zotero/             # Zotero集成
│   ├── Obsidian/           # Obsidian集成
│   ├── ResearchRabbit/     # ResearchRabbit集成
│   └── MinerU/             # MinerU配置
├── Projects/                # 研究项目
│   ├── Project_Template/   # 项目模板
│   └── Active_Projects/    # 活跃项目
├── Collaboration/           # 协作文档
│   ├── Ideas/              # 想法记录
│   ├── Process_Docs/       # 过程文档
│   └── Incremental_Updates/# 增量更新
├── Outputs/                 # 研究成果
├── Scripts/                 # 自动化脚本
├── Docs/                    # 项目文档
└── plans/                   # 规划文档
```

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Git
- Zotero（安装在 `D:\Program Files (x86)\Zotero`）
- Obsidian（安装在 `D:\Program Files (x86)\Obsidian`）

### 安装步骤

1. **克隆项目**（如果使用远程仓库）
```bash
git clone <repository-url>
cd 学术史研究
```

2. **安装MinerU**
```bash
pip install magic-pdf[full]
magic-pdf --download-models
```

3. **配置Git**
```bash
git config user.name "你的名字"
git config user.email "你的邮箱"
```

4. **配置软件集成**
- 参考 [`Docs/Integration_Guide.md`](Docs/Integration_Guide.md)

### 基本使用

1. **添加新文献**
```bash
# 将PDF放入对应目录
cp paper.pdf Literature/PDFs/By_Topic/主题名/

# 解析PDF
python Integration/MinerU/Processing_Scripts/parse_single.py Literature/PDFs/By_Topic/主题名/paper.pdf
```

2. **生成笔记**
- 在Obsidian中使用Literature Note模板

3. **更新知识图谱**
```bash
python Scripts/Data_Processing/generate_concept_network.py
```

4. **提交更改**
```bash
git add .
git commit -m "data(literature): 添加新文献"
git push origin main
```

## 📚 文档

- [**用户指南**](Docs/User_Guide.md)：详细的使用说明
- [**工作流程指南**](Docs/Workflow_Guide.md)：各类研究任务的标准流程
- [**集成指南**](Docs/Integration_Guide.md)：软件集成配置说明
- [**Git指南**](Docs/Git_Guide.md)：版本控制和协作日志系统
- [**项目架构设计**](plans/项目架构设计.md)：完整的架构设计文档

## 🛠️ 核心功能

### 1. 文献管理工作流

```mermaid
graph LR
    A[PDF文献] --> B[MinerU解析]
    B --> C[Zotero管理]
    C --> D[Obsidian笔记]
    D --> E[ResearchRabbit网络]
    E --> F[知识图谱]
```

### 2. AI辅助分析

- 文献快速解读
- 概念提取与关联
- 学术时间线生成
- 文献综述生成

详见 [`AI_Tools/README.md`](AI_Tools/README.md)

### 3. 知识图谱构建

- 概念网络
- 作者网络
- 引用网络
- 时间线可视化

### 4. 协作与版本控制

- Git版本控制
- 每日工作日志
- 变更日志自动生成
- 跨设备同步

## 🔧 配置文件

- [`.gitignore`](.gitignore)：Git忽略规则
- [`Integration/MinerU/Config.yaml`](Integration/MinerU/Config.yaml)：MinerU配置
- [`.env`](.env)：环境变量（不提交到Git）

## 📝 模板

项目提供了多种模板：

- [想法记录模板](Collaboration/Ideas/TEMPLATE_Idea.md)
- [会议记录模板](Collaboration/Process_Docs/Meeting_Notes/TEMPLATE_Meeting.md)
- [进度报告模板](Collaboration/Process_Docs/Progress_Reports/TEMPLATE_Progress.md)
- [决策日志模板](Collaboration/Process_Docs/Decision_Logs/TEMPLATE_Decision.md)
- [文献笔记模板](Integration/Obsidian/Templates/Literature_Note.md)

## 🤝 协作

### 提交规范

遵循Conventional Commits规范：

```
<type>(<scope>): <subject>
```

类型：
- `feat`：新功能
- `fix`：修复问题
- `docs`：文档更新
- `data`：数据更新
- `analysis`：分析结果

详见 [`Docs/Git_Guide.md`](Docs/Git_Guide.md)

### 工作流程

1. 拉取最新代码：`git pull origin main`
2. 创建分支（可选）：`git checkout -b feature/new-feature`
3. 进行工作并提交
4. 推送到远程：`git push origin main`

## 📊 项目状态

- **当前版本**：v0.1（初始架构）
- **活跃项目**：待添加
- **文献数量**：待添加
- **概念网络节点**：待添加

## 🔗 相关资源

### 软件
- [Zotero](https://www.zotero.org/)：文献管理
- [Obsidian](https://obsidian.md/)：知识库管理
- [ResearchRabbit](https://researchrabbit.ai/)：文献网络
- [MinerU](https://github.com/opendatalab/MinerU)：PDF解析

### 学习资源
- [Obsidian文档](https://help.obsidian.md/)
- [Zotero文档](https://www.zotero.org/support/)
- [Git教程](https://www.liaoxuefeng.com/wiki/896043488029600)

## 🐛 问题反馈

如遇到问题，请：
1. 查看相关文档
2. 检查日志文件
3. 在Git仓库提交Issue

## 📄 许可证

[待定]

## 👥 贡献者

[待添加]

## 📅 更新日志

查看 [`Collaboration/Incremental_Updates/Change_Logs/`](Collaboration/Incremental_Updates/Change_Logs/) 了解详细更新历史。

---

**最后更新**：2026-04-25  
**项目维护者**：[待添加]
