# 08 — 深度睡眠

[English](README.md) | 简体中文

## 功能

关闭外设后进入深度睡眠，通过定时器或 BOOT 键唤醒。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 电池测试需连接匹配的电池。

## 怎么运行

加载 ESP-IDF 环境，按[板型准备说明](../README_ZH.md#board-manager)补入板型。在本示例目录执行（Ubuntu Bash）：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

屏幕显示休眠状态，触发设定的唤醒事件后重新启动。

## 常见问题

若屏幕无显示，检查 GPIO38 外设电源和 2.13 寸面板配置。
