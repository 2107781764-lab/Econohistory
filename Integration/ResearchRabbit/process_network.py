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