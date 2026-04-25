@echo off
REM 设置MinerU为默认PDF处理工具

REM 创建右键菜单项
reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.pdf\shell\ParseWithMinerU" /ve /d "使用MinerU解析" /f
reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.pdf\shell\ParseWithMinerU\command" /ve /d "python \"%~dp0parse_single.py\" \"%%1\"" /f

echo MinerU已设置为PDF右键菜单选项
pause