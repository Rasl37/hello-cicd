import os 
import sys
import subprocess

subprocess.run([sys.executable, "main.py"], check=True)

assert os.path.exists("hello.txt"), "Файл hello.txt не создался"

with open("hello.txt", "r", encoding="utf-8") as f:
    text = f.read()

assert "Hello World" in text, "Нет текста Hello World"
assert "Version:" in text, "Нет версии в файле"
assert "OS:" in text, "Нет имени OC в файле"

print("ТЕСТ ПРОЙДЕН. В файле:", text.strip())