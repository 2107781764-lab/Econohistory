# Git版本控制和协作日志系统配置

## 概述

本文档说明如何配置Git版本控制系统和建立完善的协作日志管理机制。

## Git初始化

### 1. 初始化仓库

```bash
# 在项目根目录执行
cd c:/Users/lenovo/Desktop/学术史研究
git init

# 配置用户信息
git config user.name "你的名字"
git config user.email "你的邮箱"

# 配置默认分支名
git config init.defaultBranch main
```

### 2. 创建.gitignore

创建 [`.gitignore`](../.gitignore) 文件：

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# Jupyter Notebook
.ipynb_checkpoints

# 环境变量
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# 操作系统
.DS_Store
Thumbs.db
desktop.ini

# 临时文件
*.tmp
*.temp
*.log
*.cache

# 大文件（使用Git LFS）
*.pdf
*.docx
*.pptx
*.zip
*.rar

# Obsidian
.obsidian/workspace
.obsidian/workspace.json
.obsidian/cache/

# Zotero
*.sqlite-journal
*.bak

# MinerU缓存
cache/mineru/

# 输出文件（可选择性忽略）
# Outputs/
# Literature/Parsed/

# 个人笔记（如果不想共享）
# Personal_Notes/
```

### 3. 配置Git LFS

对于大文件（PDF等），使用Git LFS：

```bash
# 安装Git LFS
git lfs install

# 跟踪大文件类型
git lfs track "*.pdf"
git lfs track "*.docx"
git lfs track "*.pptx"
git lfs track "*.zip"

# 提交.gitattributes
git add .gitattributes
git commit -m "chore: 配置Git LFS"
```

## 分支策略

### 分支模型

```mermaid
gitGraph
    commit id: "初始化"
    branch develop
    checkout develop
    commit id: "开发环境配置"
    branch feature/literature-analysis
    checkout feature/literature-analysis
    commit id: "添加文献分析功能"
    commit id: "完善分析逻辑"
    checkout develop
    merge feature/literature-analysis
    checkout main
    merge develop tag: "v1.0"
```

### 分支命名规范

- `main`：稳定的生产版本
- `develop`：开发分支
- `feature/*`：新功能开发
  - `feature/literature-network`
  - `feature/ai-prompts`
- `docs/*`：文档更新
  - `docs/user-guide`
  - `docs/api-reference`
- `fix/*`：问题修复
  - `fix/parsing-error`
- `data/*`：数据更新
  - `data/new-literature`
- `analysis/*`：分析结果
  - `analysis/concept-network`

### 分支操作

```bash
# 创建并切换到新分支
git checkout -b feature/new-feature

# 查看所有分支
git branch -a

# 切换分支
git checkout develop

# 合并分支
git merge feature/new-feature

# 删除已合并的分支
git branch -d feature/new-feature
```

## 提交规范

### Commit Message格式

遵循Conventional Commits规范：

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type类型

- `feat`：新功能
- `fix`：修复问题
- `docs`：文档更新
- `style`：代码格式（不影响功能）
- `refactor`：重构
- `test`：测试相关
- `chore`：构建/工具配置
- `data`：数据更新
- `analysis`：分析结果
- `literature`：文献添加

### 示例

```bash
# 新功能
git commit -m "feat(mineru): 添加批量PDF解析功能"

# 文档更新
git commit -m "docs(guide): 更新用户指南"

# 数据更新
git commit -m "data(literature): 添加10篇新古典经济学文献"

# 分析结果
git commit -m "analysis(network): 更新概念网络图"

# 修复问题
git commit -m "fix(zotero): 修复同步脚本错误"
```

### 详细提交

```bash
git commit -m "feat(ai-tools): 添加文献快速分析Prompt

- 创建quick_analysis.md模板
- 定义输入输出格式
- 添加使用示例
- 测试验证输出质量

Closes #123"
```

## 协作日志系统

### 日志结构

```
Collaboration/
├── Ideas/                      # 想法记录
│   ├── 2026-04-25_ideas.md
│   └── TEMPLATE_Idea.md
├── Process_Docs/               # 过程文档
│   ├── Meeting_Notes/         # 会议记录
│   ├── Progress_Reports/      # 进度报告
│   └── Decision_Logs/         # 决策日志
└── Incremental_Updates/        # 增量更新
    └── Change_Logs/           # 变更日志
```

### 自动化日志生成

#### 每日工作日志

创建 [`Scripts/Utilities/generate_daily_log.py`](../Scripts/Utilities/generate_daily_log.py)：

```python
#!/usr/bin/env python3
"""
生成每日工作日志
"""
import subprocess
from datetime import datetime
from pathlib import Path

def generate_daily_log():
    """生成今日Git活动日志"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 获取今日的提交
    result = subprocess.run(
        ['git', 'log', '--since=midnight', '--pretty=format:%h - %s (%an)'],
        capture_output=True,
        text=True
    )
    
    commits = result.stdout.strip().split('\n') if result.stdout else []
    
    # 获取今日修改的文件
    result = subprocess.run(
        ['git', 'diff', '--name-only', 'HEAD@{midnight}', 'HEAD'],
        capture_output=True,
        text=True
    )
    
    files = result.stdout.strip().split('\n') if result.stdout else []
    
    # 生成日志
    log_content = f"""# 工作日志 - {today}

## 提交记录

"""
    
    if commits and commits[0]:
        for commit in commits:
            log_content += f"- {commit}\n"
    else:
        log_content += "- 今日无提交\n"
    
    log_content += f"""

## 修改文件

"""
    
    if files and files[0]:
        for file in files:
            log_content += f"- {file}\n"
    else:
        log_content += "- 无文件修改\n"
    
    log_content += f"""

## 工作总结

[手动填写今日工作总结]

## 明日计划

- [ ] [任务1]
- [ ] [任务2]
- [ ] [任务3]

---
生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
    
    # 保存日志
    log_dir = Path("Collaboration/Process_Docs/Daily_Logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    
    log_file = log_dir / f"{today}.md"
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(log_content)
    
    print(f"✓ 日志已生成: {log_file}")
    return log_file

if __name__ == "__main__":
    generate_daily_log()
```

#### 变更日志生成

创建 [`Scripts/Utilities/generate_changelog.py`](../Scripts/Utilities/generate_changelog.py)：

```python
#!/usr/bin/env python3
"""
生成变更日志
"""
import subprocess
from datetime import datetime
from pathlib import Path
from collections import defaultdict

def generate_changelog(since_tag=None):
    """生成变更日志"""
    
    # 获取提交历史
    if since_tag:
        cmd = ['git', 'log', f'{since_tag}..HEAD', '--pretty=format:%h|%s|%an|%ad', '--date=short']
    else:
        cmd = ['git', 'log', '--pretty=format:%h|%s|%an|%ad', '--date=short']
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    commits = result.stdout.strip().split('\n') if result.stdout else []
    
    # 按类型分组
    grouped = defaultdict(list)
    for commit in commits:
        if not commit:
            continue
        
        parts = commit.split('|')
        if len(parts) < 4:
            continue
        
        hash_id, message, author, date = parts
        
        # 提取类型
        if ':' in message:
            type_part = message.split(':')[0]
            if '(' in type_part:
                commit_type = type_part.split('(')[0]
            else:
                commit_type = type_part
        else:
            commit_type = 'other'
        
        grouped[commit_type].append({
            'hash': hash_id,
            'message': message,
            'author': author,
            'date': date
        })
    
    # 生成Markdown
    changelog = f"""# 变更日志

生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

"""
    
    # 类型顺序
    type_order = ['feat', 'fix', 'docs', 'refactor', 'data', 'analysis', 'other']
    type_names = {
        'feat': '✨ 新功能',
        'fix': '🐛 问题修复',
        'docs': '📝 文档更新',
        'refactor': '♻️ 代码重构',
        'data': '📊 数据更新',
        'analysis': '🔬 分析结果',
        'other': '📦 其他'
    }
    
    for commit_type in type_order:
        if commit_type in grouped:
            changelog += f"## {type_names.get(commit_type, commit_type.title())}\n\n"
            for commit in grouped[commit_type]:
                changelog += f"- {commit['message']} ([{commit['hash']}](../../commit/{commit['hash']})) - {commit['author']} - {commit['date']}\n"
            changelog += "\n"
    
    # 保存
    log_dir = Path("Collaboration/Incremental_Updates/Change_Logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d")
    log_file = log_dir / f"CHANGELOG_{timestamp}.md"
    
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(changelog)
    
    print(f"✓ 变更日志已生成: {log_file}")
    return log_file

if __name__ == "__main__":
    import sys
    since_tag = sys.argv[1] if len(sys.argv) > 1 else None
    generate_changelog(since_tag)
```

### 决策日志模板

创建 [`Collaboration/Process_Docs/Decision_Logs/TEMPLATE_Decision.md`](../Collaboration/Process_Docs/Decision_Logs/TEMPLATE_Decision.md)：

```markdown
# 决策记录 - [决策标题]

**日期**：[YYYY-MM-DD]  
**决策者**：[姓名/团队]  
**状态**：🟢 已批准 / 🟡 待定 / 🔴 已拒绝

---

## 背景

[描述需要做出决策的背景和原因]

## 问题陈述

[清晰陈述需要解决的问题]

## 考虑的方案

### 方案1：[方案名称]

**描述**：
[详细描述方案]

**优点**：
- [优点1]
- [优点2]

**缺点**：
- [缺点1]
- [缺点2]

**成本/资源**：
[所需资源]

---

### 方案2：[方案名称]

**描述**：
[详细描述方案]

**优点**：
- [优点1]
- [优点2]

**缺点**：
- [缺点1]
- [缺点2]

**成本/资源**：
[所需资源]

---

### 方案3：[方案名称]

**描述**：
[详细描述方案]

**优点**：
- [优点1]

**缺点**：
- [缺点1]

**成本/资源**：
[所需资源]

---

## 决策

**选择的方案**：[方案名称]

**理由**：
[详细说明选择该方案的理由]

## 实施计划

1. [步骤1]
2. [步骤2]
3. [步骤3]

**时间线**：
- [里程碑1]：[日期]
- [里程碑2]：[日期]

**负责人**：[姓名]

## 预期结果

[描述预期达到的结果]

## 风险和缓解措施

**风险1**：[描述]
- 缓解措施：[措施]

**风险2**：[描述]
- 缓解措施：[措施]

## 评估标准

[如何评估决策的成功]

## 后续跟进

- [ ] [跟进事项1] - [日期]
- [ ] [跟进事项2] - [日期]

## 相关文档

- [[文档1]]
- [[文档2]]

---

**记录人**：[姓名]  
**审核人**：[姓名]  
**最后更新**：[YYYY-MM-DD]
```

## 工作流程

### 日常工作流

```bash
# 1. 早上开始工作
git pull origin main

# 2. 创建工作分支（如需要）
git checkout -b work/$(date +%Y-%m-%d)

# 3. 工作中定期提交
git add .
git commit -m "work: 阶段性保存"

# 4. 晚上结束工作
python Scripts/Utilities/generate_daily_log.py
git add .
git commit -m "docs: 每日工作日志 $(date +%Y-%m-%d)"
git push origin main
```

### 功能开发流程

```bash
# 1. 创建功能分支
git checkout -b feature/new-analysis-tool

# 2. 开发和提交
git add .
git commit -m "feat(analysis): 添加新的分析工具"

# 3. 推送到远程
git push origin feature/new-analysis-tool

# 4. 创建Pull Request（如使用GitHub/GitLab）
# 在Web界面操作

# 5. 合并后删除分支
git checkout main
git pull origin main
git branch -d feature/new-analysis-tool
```

### 数据更新流程

```bash
# 1. 添加新文献
cp new_paper.pdf Literature/PDFs/By_Topic/主题/

# 2. 解析和处理
python Integration/MinerU/Processing_Scripts/parse_single.py Literature/PDFs/By_Topic/主题/new_paper.pdf

# 3. 提交
git add Literature/
git commit -m "data(literature): 添加[作者][年份]文献"

# 4. 推送
git push origin main
```

## 远程仓库配置

### GitHub/GitLab设置

```bash
# 添加远程仓库
git remote add origin https://github.com/username/repo.git

# 或使用SSH
git remote add origin git@github.com:username/repo.git

# 首次推送
git push -u origin main

# 后续推送
git push origin main
```

### 多人协作

```bash
# 克隆仓库
git clone https://github.com/username/repo.git

# 拉取最新更改
git pull origin main

# 查看远程分支
git branch -r

# 检出远程分支
git checkout -b feature/remote-feature origin/feature/remote-feature
```

## 冲突解决

### 识别冲突

```bash
# 拉取时发生冲突
git pull origin main
# Auto-merging file.md
# CONFLICT (content): Merge conflict in file.md

# 查看冲突文件
git status
```

### 解决冲突

```bash
# 1. 打开冲突文件，查找冲突标记
<<<<<<< HEAD
你的更改
=======
远程更改
>>>>>>> origin/main

# 2. 手动编辑，保留需要的内容

# 3. 标记为已解决
git add file.md

# 4. 完成合并
git commit -m "merge: 解决冲突"
```

### 冲突预防

```bash
# 工作前先拉取
git pull origin main

# 频繁提交和推送
git push origin main

# 使用分支隔离工作
git checkout -b feature/my-work
```

## 备份策略

### 本地备份

```bash
# 创建备份脚本
# Scripts/Backup/backup_project.py

import shutil
from datetime import datetime
from pathlib import Path

def backup_project():
    """备份整个项目"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = Path(f"../Backups/学术史研究_{timestamp}")
    
    # 复制项目
    shutil.copytree(".", backup_dir, ignore=shutil.ignore_patterns(
        '.git', '__pycache__', '*.pyc', 'cache', 'temp'
    ))
    
    print(f"✓ 备份完成: {backup_dir}")

if __name__ == "__main__":
    backup_project()
```

### 远程备份

```bash
# 推送到多个远程仓库
git remote add backup https://gitlab.com/username/repo.git
git push backup main

# 或使用云存储同步
# 配置OneDrive/Dropbox/Google Drive同步项目目录
```

## 标签管理

### 创建标签

```bash
# 轻量标签
git tag v1.0

# 附注标签（推荐）
git tag -a v1.0 -m "版本1.0：完成基础框架"

# 为特定提交打标签
git tag -a v0.9 <commit-hash> -m "版本0.9"
```

### 推送标签

```bash
# 推送单个标签
git push origin v1.0

# 推送所有标签
git push origin --tags
```

### 查看标签

```bash
# 列出所有标签
git tag

# 查看标签信息
git show v1.0
```

## Git Hooks

### 提交前检查

创建 `.git/hooks/pre-commit`：

```bash
#!/bin/bash
# 提交前检查

echo "运行提交前检查..."

# 检查Python语法
python -m py_compile Scripts/**/*.py
if [ $? -ne 0 ]; then
    echo "❌ Python语法错误"
    exit 1
fi

# 检查大文件
large_files=$(git diff --cached --name-only | xargs ls -l 2>/dev/null | awk '$5 > 10485760 {print $9}')
if [ -n "$large_files" ]; then
    echo "❌ 发现大文件（>10MB），请使用Git LFS："
    echo "$large_files"
    exit 1
fi

echo "✓ 检查通过"
exit 0
```

### 提交信息检查

创建 `.git/hooks/commit-msg`：

```bash
#!/bin/bash
# 检查提交信息格式

commit_msg=$(cat "$1")

# 检查格式：type(scope): subject
if ! echo "$commit_msg" | grep -qE "^(feat|fix|docs|style|refactor|test|chore|data|analysis|literature)(\(.+\))?: .+"; then
    echo "❌ 提交信息格式错误"
    echo "格式应为：type(scope): subject"
    echo "例如：feat(mineru): 添加批量解析功能"
    exit 1
fi

echo "✓ 提交信息格式正确"
exit 0
```

## 最佳实践

### 提交频率
- ✅ 完成一个小功能就提交
- ✅ 每天至少提交一次
- ✅ 重要节点立即提交
- ❌ 不要积累大量更改后一次提交

### 提交内容
- ✅ 每次提交只包含相关更改
- ✅ 提交信息清晰描述做了什么
- ✅ 大功能分多次提交
- ❌ 不要混合不相关的更改

### 分支使用
- ✅ 主分支保持稳定
- ✅ 新功能使用独立分支
- ✅ 及时合并和删除已完成的分支
- ❌ 不要在主分支直接开发大功能

### 协作
- ✅ 工作前先拉取最新代码
- ✅ 频繁推送到远程
- ✅ 及时解决冲突
- ✅ 代码审查后再合并

## 故障排除

### 撤销更改

```bash
# 撤销工作区更改
git checkout -- file.md

# 撤销暂存区更改
git reset HEAD file.md

# 撤销最后一次提交（保留更改）
git reset --soft HEAD^

# 撤销最后一次提交（丢弃更改）
git reset --hard HEAD^
```

### 恢复文件

```bash
# 恢复已删除的文件
git checkout HEAD -- file.md

# 从特定提交恢复
git checkout <commit-hash> -- file.md
```

### 清理仓库

```bash
# 清理未跟踪的文件
git clean -fd

# 清理忽略的文件
git clean -fdx

# 垃圾回收
git gc --aggressive
```

## 进阶技巧

### 交互式暂存

```bash
# 选择性暂存更改
git add -p file.md
```

### 储藏更改

```bash
# 储藏当前更改
git stash

# 查看储藏列表
git stash list

# 应用储藏
git stash apply

# 应用并删除储藏
git stash pop
```

### 重写历史

```bash
# 修改最后一次提交
git commit --amend

# 交互式变基
git rebase -i HEAD~3
```

## 资源

### 学习资源
- Pro Git Book: https://git-scm.com/book/zh/v2
- Git教程: https://www.liaoxuefeng.com/wiki/896043488029600

### 工具
- GitKraken: 图形化Git客户端
- SourceTree: 免费Git GUI
- Git Extensions: Windows Git工具

### 参考
- Conventional Commits: https://www.conventionalcommits.org/
- Git Flow: https://nvie.com/posts/a-successful-git-branching-model/
