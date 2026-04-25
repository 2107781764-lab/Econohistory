import os
import sys
import json
from pathlib import Path

def setup_mcp():
    appdata = os.environ.get('APPDATA')
    if not appdata:
        print("Error: APPDATA environment variable not found.")
        return

    settings_dir = Path(appdata) / 'Code' / 'User' / 'globalStorage' / 'rooveterinaryinc.roo-cline' / 'settings'
    settings_dir.mkdir(parents=True, exist_ok=True)
    settings_file = settings_dir / 'cline_mcp_settings.json'

    if settings_file.exists():
        with open(settings_file, 'r', encoding='utf-8') as f:
            try:
                settings = json.load(f)
            except json.JSONDecodeError:
                settings = {"mcpServers": {}}
    else:
        settings = {"mcpServers": {}}

    if "mcpServers" not in settings:
        settings["mcpServers"] = {}

    project_dir = r"c:\Users\lenovo\Desktop\学术史研究"
    mcp_script = os.path.join(project_dir, "Integration", "MCP_Servers", "zotero_mcp.py")

    settings["mcpServers"]["zotero"] = {
        "command": sys.executable,
        "args": [mcp_script],
        "env": {
            "ZOTERO_API_KEY": "lmINtMQB1jviQ21us537GCmW",
            "ZOTERO_USER_ID": "17957012"
        },
        "disabled": False,
        "autoApprove": []
    }

    with open(settings_file, 'w', encoding='utf-8') as f:
        json.dump(settings, f, indent=2)

    print(f"MCP settings updated successfully at {settings_file}")

if __name__ == "__main__":
    setup_mcp()
