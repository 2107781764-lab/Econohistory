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
                           for c in item['data'].get('creators', []) if 'firstName' in c and 'lastName' in c],
                'year': item['data'].get('date', '')[:4],
                'journal': item['data'].get('publicationTitle', ''),
                'doi': item['data'].get('DOI', ''),
                'tags': [t['tag'] for t in item['data'].get('tags', [])],
                'zotero_key': item['key']
            }
            
            # 保存元数据
            output_file = Path(f"Literature/Parsed/Structured/{item['key']}.json")
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)
            
            print(f"✓ 同步: {metadata['title']}")

if __name__ == "__main__":
    sync_from_zotero()