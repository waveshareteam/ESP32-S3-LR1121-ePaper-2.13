# 08 — 深度睡眠

[English](README.md) | 简体中文

## 功能

关闭外设后进入深度睡眠，通过定时器或 BOOT 键唤醒。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 电池测试需连接匹配的电池。

## 怎么运行

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

屏幕显示休眠状态，触发设定的唤醒事件后重新启动。

## 常见问题

默认 600 秒定时唤醒，或由 BOOT 低电平唤醒；入睡前松开 BOOT，休眠准备失败时查看串口日志。
