$ErrorActionPreference = "Stop"

python -m pip install --upgrade pip
python -m pip install -e . pyinstaller
pyinstaller --clean --noconfirm packaging/PDFWork.spec

Write-Host "Built Windows executable: dist\PDFWork.exe"
