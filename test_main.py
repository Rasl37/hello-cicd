import os 
import sys
import subprocess

subprocess.run([sys.executable, "main.py"], check=True)

assert os.path.exists("hello.txt"), "hello.txt was not created"

with open("hello.txt", "r", encoding="utf-8") as f:
    text = f.read()

assert "Hello World" in text, "Missing Hello World in hello.txt"
assert "Version:" in text, "Missing Version in hello.txt"
assert "OS:" in text, "Missing OS in hello.txt"

print("TEST PASSED! File content:", text.strip())