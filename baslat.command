#!/bin/bash
cd "$(dirname "$0")"
clear
./.venv/bin/python main.py
echo ""
read -n 1 -s -r -p "Kapatmak için bir tuşa basın..."