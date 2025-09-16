# PowerShell script to set UTF-8 encoding and run the app
$OutputEncoding = [Console]::OutputEncoding = [Text.UTF8Encoding]::UTF8
python main.py
