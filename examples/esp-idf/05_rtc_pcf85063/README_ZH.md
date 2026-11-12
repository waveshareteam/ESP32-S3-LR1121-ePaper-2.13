# 05 — PCF85063A 时钟

[English](README.md) | 简体中文

## 功能

读取板载 RTC 的日期和时间。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。

## 怎么运行

加载 ESP-IDF 环境，按[板型准备说明](../README_ZH.md#board-manager)补入板型。在本示例目录执行（Ubuntu Bash）：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸显示 RTC 时间。

## 常见问题

若屏幕无显示，检查 GPIO38 外设电源和 2.13 寸面板配置。
