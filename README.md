# hello-cicd

Учебный проект по **CI/CD на GitHub Actions**: простое приложение на Python с автотестом, кроссплатформенной сборкой бинарников под Windows и Linux, публикацией релизов по тегам и проверкой на локальном `self-hosted` раннере.

## Что делает программа

Скрипт `main.py` создаёт файл `hello.txt` и записывает в него приветствие, текущую версию и название ОС:

```text
Hello World! Version: 1.1, OS: Windows
```

## Файлы проекта

- `main.py` — основная программа (стандартная библиотека Python).
- `test_main.py` — автотест: запускает `main.py` и проверяет, что `hello.txt` создался и содержит нужные данные.
- `.github/workflows/ci-cd.yml` — основной CI/CD пайплайн.
- `.github/workflows/self-hosted-test.yml` — отдельный ручной запуск теста на собственном Linux-сервере.

## Как работает CI/CD

1. **При `push` в ветку `main`:**
   - Параллельно запускаются два облачных раннера GitHub (`windows-latest` и `ubuntu-latest`).
   - На каждом прогоняется автотест `python test_main.py` (если тест падает — сборка останавливается).
   - С помощью `PyInstaller --onefile` собираются автономные файлы: `hello-windows.exe` и `hello-linux`.
   - Собранные бинарники сразу запускаются для проверки и сохраняются в артефакты.
2. **При `push` тега вида `v*` (например, `v1.0`, `v1.1`):**
   - После успешного прохождения тестов и сборки на обеих ОС автоматически создаётся **GitHub Release**, к которому прикрепляются оба готовых файла (`hello-windows.exe` и `hello-linux`).
3. **Self-hosted runner (`workflow_dispatch`):**
   - Пайплайн `self-hosted-test.yml` запускается вручную и выполняет тест на собственной виртуальной машине Ubuntu (Oracle VirtualBox) через `runs-on: self-hosted`.

## Запуск локально

```bash
python main.py
python test_main.py
```
