# Changelog

本專案的所有重要變更都會記錄在此檔案。
格式參考 Keep a Changelog，版本號遵循語意化版本（Semantic Versioning）。

## [0.1.0] - 2026-12-22

### Added
- 專案初始化：README 專案簡介、Python `.gitignore`、`requirements.txt`
- README 安裝說明
- 程式碼品質工具：ruff（lint＋格式化）、mypy、pytest，以及 pre-commit hook
- Pull request 範本（改了什麼／為什麼／怎麼測試）
- `utils.timing.timer`：計算函式執行時間的 decorator，使用 `functools.wraps` 保留原函式資訊
- `utils.timing.timed`：計算區塊執行時間的 context manager，發生例外時也會印出耗時