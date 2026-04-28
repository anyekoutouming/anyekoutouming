# Hermes OpenClaw 稳定性验证清单

## A. 基线检查
1. 读取同步配置与 SSH key
2. 确认 ssh 与 scp 在 PATH 中可用
3. 确认 PMO dispatch-center 仍在刷新

## B. 缺失目录回归
- 运行一个不存在的 run_id
- 必须看到：
  - status=REMOTE_MISSING
  - file_count=0
  - exit_code=0

## C. 空目录回归
- 运行一个存在但空的 run_id
- 必须看到：
  - status=REMOTE_EMPTY
  - file_count=0
  - exit_code=0

## D. 实际拉回回归
- 运行一个确认有产物的 run_id
- 必须看到：
  - status=PULLED
  - file_count 大于 0
  - 收件位写入 summary 与 manifest

## E. 失败时回到哪里查
- 先看 logs 目录下 openclaw-pull 或 watchdog 记录
- 再看 openclaw-exchange 的 inbox 收件位
- 最后看 PMO 报告与 dispatch health
