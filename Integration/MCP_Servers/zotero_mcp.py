from mcp.server.fastmcp import FastMCP
from pyzotero import zotero
import os
from dotenv import load_dotenv

# 加载环境变量
# 假设 .env 文件在项目根目录
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env')
load_dotenv(env_path)

# 初始化 MCP 服务器
mcp = FastMCP("Zotero")

# 获取 Zotero 客户端
def get_zotero_client():
    api_key = os.getenv('ZOTERO_API_KEY')
    user_id = os.getenv('ZOTERO_USER_ID')
    if not api_key or not user_id:
        raise ValueError("ZOTERO_API_KEY or ZOTERO_USER_ID not set in environment")
    return zotero.Zotero(user_id, 'user', api_key)

@mcp.tool()
def search_zotero(query: str, limit: int = 5) -> str:
    """
    Search the Zotero library for a given query.
    
    Args:
        query: The search term (e.g., author name, title keyword, tag).
        limit: Maximum number of results to return.
    """
    try:
        zot = get_zotero_client()
        items = zot.items(q=query, limit=limit)
        
        if not items:
            return f"No results found for query: {query}"
            
        results = []
        for item in items:
            data = item['data']
            title = data.get('title', 'No Title')
            item_type = data.get('itemType', 'Unknown')
            creators = data.get('creators', [])
            authors = ", ".join([f"{c.get('firstName', '')} {c.get('lastName', '')}".strip() for c in creators if 'lastName' in c])
            date = data.get('date', 'No Date')
            abstract = data.get('abstractNote', 'No Abstract')
            
            results.append(f"Title: {title}\nAuthors: {authors}\nDate: {date}\nType: {item_type}\nAbstract: {abstract}\n---")
            
        return "\n".join(results)
    except Exception as e:
        return f"Error searching Zotero: {str(e)}"

@mcp.tool()
def get_recent_items(limit: int = 5) -> str:
    """
    Get the most recently added items from the Zotero library.
    
    Args:
        limit: Maximum number of results to return.
    """
    try:
        zot = get_zotero_client()
        items = zot.top(limit=limit, sort='dateAdded', direction='desc')
        
        if not items:
            return "Library is empty."
            
        results = []
        for item in items:
            data = item['data']
            title = data.get('title', 'No Title')
            authors = ", ".join([f"{c.get('firstName', '')} {c.get('lastName', '')}".strip() for c in data.get('creators', []) if 'lastName' in c])
            date = data.get('date', 'No Date')
            
            results.append(f"- {title} ({authors}, {date})")
            
        return "\n".join(results)
    except Exception as e:
        return f"Error getting recent items: {str(e)}"

if __name__ == "__main__":
    mcp.run()
