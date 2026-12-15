@echo off
REM Inicia o Treino Python (servidor local). Pode dar dois cliques neste arquivo.
cd /d "%~dp0"
chcp 65001 >nul
if exist "..\.venv\Scripts\python.exe" (
    "..\.venv\Scripts\python.exe" servidor.py
) else (
    echo Nao achei o .venv do projeto. Tentando com o Python do sistema...
    python servidor.py
)
pause
