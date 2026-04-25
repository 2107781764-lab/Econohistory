import os
import sys
import subprocess
from pathlib import Path
import shutil

def print_step(msg):
    print(f"\n{'='*50}\n[STEP] {msg}\n{'='*50}")

def check_python_version():
    print_step("检查 Python 版本")
    print(f"当前 Python 版本: {sys.version}")
    if sys.version_info < (3, 8):
        print("警告: 建议使用 Python 3.8 或更高版本。")

def install_requirements():
    print_step("安装依赖包")
    requirements = [
        "pyzotero",
        "python-dotenv",
        "mcp"
    ]
    for req in requirements:
        print(f"正在安装 {req}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", req])

def setup_env_file():
    print_step("配置环境变量文件")
    env_file = Path('.env')
    env_example = Path('.env.example')
    
    if not env_file.exists():
        if env_example.exists():
            shutil.copy(env_example, env_file)
            print("已从 .env.example 创建 .env 文件。")
            print("请记得修改 .env 文件，填入您的 Zotero API Key 和 User ID！")
        else:
            print("警告: 找不到 .env.example 文件。")
    else:
        print(".env 文件已存在，跳过创建。")

def setup_mcp_server():
    print_step("配置 Roo Code MCP 服务器")
    setup_script = Path('Scripts/Utilities/setup_mcp.py')
    if setup_script.exists():
        subprocess.check_call([sys.executable, str(setup_script)])
    else:
        print("警告: 找不到 MCP 配置脚本 (Scripts/Utilities/setup_mcp.py)。")

def main():
    print("开始初始化经济学学术史研究环境...\n")
    
    check_python_version()
    install_requirements()
    setup_env_file()
    setup_mcp_server()
    
    print_step("初始化完成！")
    print("""
后续手动步骤提醒：
1. 请确保已安装 Zotero、Obsidian 和 ResearchRabbit。
2. 请在 .env 文件中填入您的 Zotero 凭据。
3. 如果需要使用 MinerU，请确保已正确安装 magic-pdf。
4. 重启您的 VS Code 或 Roo Code 插件以加载 MCP 服务器。
    """)

if __name__ == "__main__":
    main()
