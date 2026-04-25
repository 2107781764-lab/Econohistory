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