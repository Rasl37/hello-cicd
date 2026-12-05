import platform

VERSION = "1.0"
OS_NAME = platform.system()

with open("hello.txt", "w", encoding="utf-8") as f:
    f.write(f"Hello World! Version: {VERSION}, OS: {OS_NAME}\n")

print(f"Готово! Создан hello.txt ({VERSION}, {OS_NAME})")