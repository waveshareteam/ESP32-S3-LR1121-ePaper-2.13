# 05 — PCF85063A 时钟

[English](README.md) | 简体中文

## 功能

读取板载 RTC 的日期和时间。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。

## 怎么运行

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸显示 RTC 时间。

## 常见问题

RTC 应保存有效日期和时间；示例在时间无效时初始化为 2026-01-01 12:00:00。
