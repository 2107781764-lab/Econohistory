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