import os
from pyzotero import zotero
from dotenv import load_dotenv
import sys

# 设置标准输出编码为 UTF-8 以支持特殊字符
if sys.stdout.encoding != 'utf-8':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def test_zotero_connection():
    # 加载 .env 文件
    load_dotenv()
    
    api_key = os.getenv('ZOTERO_API_KEY')
    user_id = os.getenv('ZOTERO_USER_ID')
    
    if not api_key or api_key == 'your_zotero_api_key_here':
        print("[Error] ZOTERO_API_KEY 未设置。请在 .env 文件中填写您的 API Key。")
        return
    
    if not user_id or user_id == 'your_zotero_user_id_here':
        print("[Error] ZOTERO_USER_ID 未设置。请在 .env 文件中填写您的 User ID。")
        return
    
    try:
        zot = zotero.Zotero(user_id, 'user', api_key)
        # 尝试获取最近的一个条目来验证连接
        items = zot.top(limit=1)
        print("[Success] 成功连接到 Zotero 库！")
        if items:
            print(f"最近更新的条目: {items[0]['data'].get('title', '无标题')}")
        else:
            print("您的库中目前没有条目。")
            
    except Exception as e:
        print(f"[Failed] 连接失败: {str(e)}")
        print("\n请检查：")
        print("1. API Key 是否正确。")
        print("2. User ID 是否正确。")
        print("3. 是否在官网设置中勾选了 'Allow library access'。")

if __name__ == "__main__":
    test_zotero_connection()
