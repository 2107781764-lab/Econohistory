@echo off
REM 快捷命令集合

if "%1"=="parse" (
    python Integration/MinerU/Processing_Scripts/parse_single.py %2
) else if "%1"=="sync" (
    python Integration/Zotero/Sync_Scripts/sync_from_zotero.py
) else if "%1"=="network" (
    python Integration/ResearchRabbit/process_network.py %2
) else if "%1"=="auto" (
    python Integration/auto_workflow.py %2
) else (
    echo 可用命令:
    echo   parse [PDF路径]     - 解析PDF
    echo   sync                - 同步Zotero
    echo   network [JSON路径]  - 处理网络数据
    echo   auto [PDF路径]      - 自动化流程
)