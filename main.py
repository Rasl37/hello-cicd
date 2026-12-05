import platform

VERSION = "1.1"
OS_NAME = platform.system()

with open("hello.txt", "w", encoding="utf-8") as f:
    f.write(f"Hello World! Version: {VERSION}, OS: {OS_NAME}\n")

print(f"Done! Created hello.txt ({VERSION}, {OS_NAME})")