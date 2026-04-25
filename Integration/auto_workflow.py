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