#!/bin/zsh
# 每日 13:50 重启 AutoClaw2：14:00 浏览器管线批前给执行器一个干净实例
# （12-08 起 TM06 14:00 起跑常挂死并堵死执行队列，13:55-16:00 全灭；背景见 repo 台账 12-10/12-11 节）
osascript -e 'quit app "AutoClaw2"' >/dev/null 2>&1
sleep 6
open -ga "AutoClaw2" >/dev/null 2>&1
