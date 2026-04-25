# 软件集成指南

## 概述

本指南详细说明如何配置和集成Zotero、Obsidian、ResearchRabbit和MinerU，实现无缝的学术研究工作流。

## 目录

1. [MinerU配置](#mineru配置)
2. [Zotero集成](#zotero集成)
3. [Obsidian集成](#obsidian集成)
4. [ResearchRabbit集成](#researchrabbit集成)
5. [跨软件工作流](#跨软件工作流)

## MinerU配置

### 安装

#### 前置要求
- Python 3.8+
- pip包管理器
- 足够的磁盘空间（模型文件约2GB）

#### 安装步骤

```bash
# 1. 安装MinerU完整版
pip install magic-pdf[full] -i https://pypi.org/simple

# 2. 下载模型文件
magic-pdf --download-models

# 3. 验证安装
magic-pdf --version
```

### 配置

#### 创建配置文件

在项目根目录创建 [`Integration/MinerU/Config.yaml`](../Integration/MinerU/Config.yaml)：

```yaml
# MinerU配置文件
output:
  format: markdown  # 输出格式：markdown, json, html
  directory: ./Literature/Parsed/Markdown
  structured_directory: ./Literature/Parsed/Structured

processing:
  ocr: true  # 启用OCR识别
  extract_images: true  # 提取图片
  extract_tables: true  # 提取表格
  language: en  # 主要语言：en, zh

quality:
  image_dpi: 300  # 图片DPI
  table_detection_threshold: 0.8  # 表格检测阈值

performance:
  batch_size: 5  # 批处理大小
  max_workers: 4  # 最大工作线程数
```

#### 环境变量设置

创建 `.env` 文件：

```bash
# MinerU环境变量
MINERU_CONFIG=./Integration/MinerU/Config.yaml
MINERU_OUTPUT_DIR=./Literature/Parsed
MINERU_CACHE_DIR=./cache/mineru
```

### 使用脚本

#### 单文件解析脚本

创建 [`Integration/MinerU/Processing_Scripts/parse_single.py`](../Integration/MinerU/Processing_Scripts/parse_single.py)：

```python
#!/usr/bin/env python3
"""
单个PDF文件解析脚本
"""
import sys
import os
from pathlib import Path
from magic_pdf.pipe.UNIPipe import UNIPipe
from magic_pdf.rw.DiskReaderWriter import DiskReaderWriter

def parse_pdf(pdf_path, output_dir):
    """解析单个PDF文件"""
    pdf_path = Path(pdf_path)
    output_dir = Path(output_dir)
    
    # 创建输出目录
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 初始化MinerU
    reader_writer = DiskReaderWriter(str(output_dir))
    pipe = UNIPipe(pdf_path, reader_writer)
    
    # 执行解析
    pipe.pipe_classify()
    pipe.pipe_parse()
    
    # 输出结果
    md_content = pipe.pipe_mk_markdown()
    
    # 保存Markdown
    md_file = output_dir / f"{pdf_path.stem}.md"
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"✓ 解析完成: {md_file}")
    return md_file

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python parse_single.py <PDF文件路径>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_dir = "./Literature/Parsed/Markdown"
    
    parse_pdf(pdf_path, output_dir)
```

#### 批量解析脚本

创建 [`Integration/MinerU/Processing_Scripts/batch_parse.py`](../Integration/MinerU/Processing_Scripts/batch_parse.py)：

```python
#!/usr/bin/env python3
"""
批量PDF文件解析脚本
"""
import os
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from parse_single import parse_pdf

def batch_parse(input_dir, output_dir, max_workers=4):
    """批量解析PDF文件"""
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    
    # 查找所有PDF文件
    pdf_files = list(input_dir.rglob("*.pdf"))
    print(f"找到 {len(pdf_files)} 个PDF文件")
    
    # 并行处理
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(parse_pdf, pdf, output_dir): pdf 
            for pdf in pdf_files
        }
        
        for future in as_completed(futures):
            pdf = futures[future]
            try:
                result = future.result()
                print(f"✓ {pdf.name}")
            except Exception as e:
                print(f"✗ {pdf.name}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python batch_parse.py <输入目录>")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_dir = "./Literature/Parsed/Markdown"
    
    batch_parse(input_dir, output_dir)
```

### 设为默认PDF处理工具

#### Windows系统

创建 [`Integration/MinerU/Processing_Scripts/set_default_handler.bat`](../Integration/MinerU/Processing_Scripts/set_default_handler.bat)：

```batch
@echo off
REM 设置MinerU为默认PDF处理工具

REM 创建右键菜单项
reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.pdf\shell\ParseWithMinerU" /ve /d "使用MinerU解析" /f
reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.pdf\shell\ParseWithMinerU\command" /ve /d "python \"%~dp0parse_single.py\" \"%%1\"" /f

echo MinerU已设置为PDF右键菜单选项
pause
```

## Zotero集成

### 基本配置

#### 安装路径
- Zotero安装位置：`D:\Program Files (x86)\Zotero`
- 数据目录：建议设置为项目内或独立位置

#### 必需插件

1. **Better BibTeX**
   - 下载：https://github.com/retorquere/zotero-better-bibtex/releases
   - 功能：改进的BibTeX导出，自动生成citation keys

2. **ZotFile**
   - 下载：http://zotfile.com/
   - 功能：自动重命名和移动PDF附件

3. **Zotero Storage Scanner**
   - 功能：检查损坏的附件链接

### 配置步骤

#### 1. 数据目录设置

在Zotero中：
1. 编辑 → 首选项 → 高级 → 文件和文件夹
2. 数据目录位置：选择自定义位置
3. 建议路径：`[项目根目录]/Integration/Zotero/Data`

#### 2. Better BibTeX配置

1. 编辑 → 首选项 → Better BibTeX
2. Citation key格式：`[auth:lower][year]`
3. 自动导出：
   - 格式：Better BibTeX
   - 路径：`Integration/Zotero/Export_Templates/library.bib`
   - 自动更新：启用

#### 3. ZotFile配置

1. 工具 → ZotFile Preferences
2. 源文件夹：`Literature/PDFs/Inbox`
3. 目标文件夹：`Literature/PDFs/By_Author/%a`
4. 重命名格式：`{%a_}{%y_}{%t}`

### 同步脚本

#### Zotero → 项目同步

创建 [`Integration/Zotero/Sync_Scripts/sync_from_zotero.py`](../Integration/Zotero/Sync_Scripts/sync_from_zotero.py)：

```python
#!/usr/bin/env python3
"""
从Zotero同步文献到项目
"""
import json
import shutil
from pathlib import Path
from pyzotero import zotero

# Zotero API配置
LIBRARY_ID = 'YOUR_LIBRARY_ID'
API_KEY = 'YOUR_API_KEY'
LIBRARY_TYPE = 'user'  # 或 'group'

def sync_from_zotero():
    """从Zotero同步文献"""
    # 连接Zotero
    zot = zotero.Zotero(LIBRARY_ID, LIBRARY_TYPE, API_KEY)
    
    # 获取所有条目
    items = zot.everything(zot.items())
    
    # 处理每个条目
    for item in items:
        if item['data']['itemType'] == 'journalArticle':
            # 提取元数据
            metadata = {
                'title': item['data'].get('title', ''),
                'authors': [c['firstName'] + ' ' + c['lastName'] 
                           for c in item['data'].get('creators', [])],
                'year': item['data'].get('date', '')[:4],
                'journal': item['data'].get('publicationTitle', ''),
                'doi': item['data'].get('DOI', ''),
                'tags': [t['tag'] for t in item['data'].get('tags', [])],
                'zotero_key': item['key']
            }
            
            # 保存元数据
            output_file = Path(f"Literature/Metadata/{item['key']}.json")
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)
            
            print(f"✓ 同步: {metadata['title']}")

if __name__ == "__main__":
    sync_from_zotero()
```

### 导出模板

创建 [`Integration/Zotero/Export_Templates/obsidian_template.md`](../Integration/Zotero/Export_Templates/obsidian_template.md)：

```markdown
---
title: {{title}}
authors: {{authors}}
year: {{year}}
journal: {{publicationTitle}}
doi: {{DOI}}
tags: {{tags}}
zotero_key: {{key}}
---

# {{title}}

## 文献信息
- **作者**: {{authors}}
- **年份**: {{year}}
- **期刊**: {{publicationTitle}}
- **DOI**: {{DOI}}

## 摘要
{{abstractNote}}

## 笔记

### 核心论点

### 研究方法

### 主要发现

### 个人思考

## 相关文献

## 引用
```

## Obsidian集成

### 基本配置

#### 安装路径
- Obsidian安装位置：`D:\Program Files (x86)\Obsidian`
- Vault位置：项目根目录

#### 推荐插件

1. **Zotero Integration**
   - 功能：直接从Obsidian访问Zotero
   - 配置：连接本地Zotero数据库

2. **Dataview**
   - 功能：数据查询和动态视图
   - 用途：生成文献列表、统计信息

3. **Graph Analysis**
   - 功能：知识图谱分析
   - 用途：可视化概念网络

4. **Templater**
   - 功能：高级模板系统
   - 用途：自动化笔记创建

5. **Advanced Tables**
   - 功能：表格编辑增强
   - 用途：整理文献对比表

6. **Excalidraw**
   - 功能：手绘图表
   - 用途：绘制概念图、流程图

### 插件配置

#### Zotero Integration配置

1. 安装插件
2. 设置 → Zotero Integration
3. 配置：
   - Zotero路径：`D:\Program Files (x86)\Zotero`
   - 数据库路径：`[Zotero数据目录]/zotero.sqlite`
   - 引用格式：APA 7th

#### Dataview配置

创建常用查询模板：

**文献列表查询**：
```dataview
TABLE 
  authors as "作者",
  year as "年份",
  journal as "期刊"
FROM "Literature"
WHERE tags contains "#核心文献"
SORT year DESC
```

**按主题分组**：
```dataview
LIST
FROM "Literature"
WHERE tags contains "#新古典经济学"
GROUP BY tags
```

#### Templater配置

创建 [`Integration/Obsidian/Templates/Literature_Note.md`](../Integration/Obsidian/Templates/Literature_Note.md)：

```markdown
---
title: <% tp.file.title %>
created: <% tp.date.now("YYYY-MM-DD") %>
tags: [literature, <% tp.system.prompt("主题标签") %>]
---

# <% tp.file.title %>

## 📚 文献信息
- **作者**: 
- **年份**: 
- **来源**: 
- **DOI**: 

## 📝 摘要

## 💡 核心论点

## 🔬 研究方法

## 📊 主要发现

## 🔗 关键概念
- [[]]
- [[]]

## 📖 相关文献
- [[]]
- [[]]

## 💭 个人思考

## ✅ 待办
- [ ] 深入阅读
- [ ] 查找引用文献
- [ ] 更新知识图谱

---
创建时间: <% tp.date.now("YYYY-MM-DD HH:mm") %>
```

### Vault结构

在Obsidian中组织项目：

```
[Obsidian Vault - 项目根目录]/
├── Literature/              # 文献笔记
├── Concepts/               # 概念页面
├── Authors/                # 作者页面
├── Projects/               # 项目笔记
├── Daily Notes/            # 日记
├── Templates/              # 模板
└── Attachments/            # 附件
```

### 同步配置

创建 [`Integration/Obsidian/Sync_Rules.md`](../Integration/Obsidian/Sync_Rules.md)：

```markdown
# Obsidian同步规则

## 自动同步
- 文献笔记 ← Zotero元数据
- 概念页面 ← AI提取结果
- 知识图谱 ← 网络分析数据

## 手动同步
- 项目笔记 → Git仓库
- 日记 → 协作文档
- 模板 → 项目模板库

## 排除规则
- `.obsidian/workspace` (个人工作区配置)
- `.obsidian/cache/` (缓存文件)
- `Attachments/temp/` (临时文件)
```

## ResearchRabbit集成

### 账户设置

1. 注册ResearchRabbit账户：https://researchrabbit.ai
2. 连接Zotero账户
3. 授权访问文献库

### 工作流程

#### 1. 导出Zotero集合

```python
# Integration/ResearchRabbit/export_collection.py
from pyzotero import zotero

def export_for_researchrabbit(collection_key):
    """导出Zotero集合用于ResearchRabbit"""
    zot = zotero.Zotero(LIBRARY_ID, LIBRARY_TYPE, API_KEY)
    
    # 获取集合中的条目
    items = zot.collection_items(collection_key)
    
    # 导出为BibTeX
    bibtex = zot.collection_items(collection_key, format='bibtex')
    
    # 保存
    output_file = f"Integration/ResearchRabbit/Collections/{collection_key}.bib"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(bibtex)
    
    print(f"✓ 导出完成: {output_file}")
```

#### 2. 导入到ResearchRabbit

1. 登录ResearchRabbit
2. 创建新Collection
3. 导入BibTeX文件
4. 生成引用网络

#### 3. 导出网络数据

在ResearchRabbit中：
1. 选择Collection
2. 查看Network视图
3. 导出数据（JSON格式）
4. 保存到 [`Knowledge_Graph/Networks/Citation_Networks/`](../Knowledge_Graph/Networks/Citation_Networks/)

### 数据处理脚本

创建 [`Integration/ResearchRabbit/process_network.py`](../Integration/ResearchRabbit/process_network.py)：

```python
#!/usr/bin/env python3
"""
处理ResearchRabbit导出的网络数据
"""
import json
from pathlib import Path

def process_network_data(input_file, output_dir):
    """处理网络数据并生成可视化"""
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 提取节点和边
    nodes = data.get('nodes', [])
    edges = data.get('edges', [])
    
    # 生成Mermaid图表
    mermaid_code = generate_mermaid_graph(nodes, edges)
    
    # 保存
    output_file = Path(output_dir) / f"{Path(input_file).stem}_network.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("```mermaid\n")
        f.write(mermaid_code)
        f.write("\n```")
    
    print(f"✓ 生成网络图: {output_file}")

def generate_mermaid_graph(nodes, edges):
    """生成Mermaid图表代码"""
    lines = ["graph LR"]
    
    # 添加节点
    for node in nodes:
        node_id = node['id']
        label = node.get('title', '')[:30]  # 限制长度
        lines.append(f"    {node_id}[{label}]")
    
    # 添加边
    for edge in edges:
        source = edge['source']
        target = edge['target']
        lines.append(f"    {source} --> {target}")
    
    return "\n".join(lines)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("用法: python process_network.py <网络数据JSON文件>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = "Knowledge_Graph/Visualizations/Mermaid"
    
    process_network_data(input_file, output_dir)
```

## 跨软件工作流

### 完整流程示例

```mermaid
graph TD
    A[获取PDF] --> B[Zotero导入]
    B --> C[ZotFile重命名]
    C --> D[MinerU解析]
    D --> E[生成Markdown]
    E --> F[Obsidian笔记]
    F --> G[概念提取]
    G --> H[ResearchRabbit网络]
    H --> I[知识图谱更新]
    I --> J[Git提交]
```

### 自动化脚本

创建 [`Integration/auto_workflow.py`](../Integration/auto_workflow.py)：

```python
#!/usr/bin/env python3
"""
自动化跨软件工作流
"""
import sys
from pathlib import Path

# 导入各模块
sys.path.append('Integration/MinerU/Processing_Scripts')
sys.path.append('Integration/Zotero/Sync_Scripts')
sys.path.append('Integration/ResearchRabbit')

from parse_single import parse_pdf
from sync_from_zotero import sync_from_zotero
from process_network import process_network_data

def auto_process_literature(pdf_path):
    """自动处理新文献"""
    print("=== 开始自动处理流程 ===\n")
    
    # 1. MinerU解析
    print("步骤1: 解析PDF...")
    md_file = parse_pdf(pdf_path, "Literature/Parsed/Markdown")
    
    # 2. 同步Zotero
    print("\n步骤2: 同步Zotero...")
    sync_from_zotero()
    
    # 3. 生成Obsidian笔记
    print("\n步骤3: 生成Obsidian笔记...")
    # (使用Templater插件手动完成，或编写自动化脚本)
    
    # 4. 更新知识图谱
    print("\n步骤4: 更新知识图谱...")
    # (运行概念提取和网络生成脚本)
    
    print("\n=== 处理完成 ===")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python auto_workflow.py <PDF文件路径>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    auto_process_literature(pdf_path)
```

### 快捷命令

创建 [`Integration/commands.bat`](../Integration/commands.bat)（Windows）：

```batch
@echo off
REM 快捷命令集合

if "%1"=="parse" (
    python Integration/MinerU/Processing_Scripts/parse_single.py %2
) else if "%1"=="sync" (
    python Integration/Zotero/Sync_Scripts/sync_from_zotero.py
) else if "%1"=="network" (
    python Integration/ResearchRabbit/process_network.py %2
) else if "%1"=="auto" (
    python Integration/auto_workflow.py %2
) else (
    echo 可用命令:
    echo   parse [PDF路径]     - 解析PDF
    echo   sync                - 同步Zotero
    echo   network [JSON路径]  - 处理网络数据
    echo   auto [PDF路径]      - 自动化流程
)
```

使用示例：
```bash
# 解析PDF
commands parse "Literature/PDFs/paper.pdf"

# 同步Zotero
commands sync

# 处理网络数据
commands network "data/network.json"

# 完整自动化流程
commands auto "Literature/PDFs/paper.pdf"
```

## 故障排除

### MinerU问题
- **解析失败**：检查PDF是否加密或损坏
- **中文乱码**：确认配置文件中language设置为zh
- **内存不足**：减少batch_size和max_workers

### Zotero问题
- **同步失败**：检查API密钥和网络连接
- **插件冲突**：禁用其他插件逐一测试
- **数据库锁定**：关闭Zotero后重试

### Obsidian问题
- **插件无法加载**：检查Obsidian版本兼容性
- **图谱不显示**：重建索引和缓存
- **同步冲突**：使用Git解决冲突

### ResearchRabbit问题
- **导入失败**：检查BibTeX格式
- **网络不完整**：确认文献有DOI或引用信息
- **导出限制**：分批处理大型集合

## 最佳实践

1. **定期备份**：每周备份Zotero库和Obsidian Vault
2. **版本控制**：所有配置文件纳入Git管理
3. **文档规范**：保持命名和标签的一致性
4. **自动化优先**：尽可能使用脚本自动化重复任务
5. **测试环境**：在测试数据上验证新配置

## 进阶配置

### API集成

所有软件都支持API访问，可以开发更深度的集成：

- **Zotero API**：https://www.zotero.org/support/dev/web_api/v3/start
- **Obsidian API**：通过插件开发
- **ResearchRabbit**：通过Web界面导出

### 云同步

配置云同步以实现跨设备访问：

- Zotero：使用Zotero官方同步或WebDAV
- Obsidian：使用Obsidian Sync或Git
- 项目文件：使用Git + 云存储

### 性能优化

- 使用SSD存储项目文件
- 定期清理缓存和临时文件
- 优化数据库索引
- 使用增量同步而非全量同步
