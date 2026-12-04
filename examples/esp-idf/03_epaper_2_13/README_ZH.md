# 03 — 电子纸显示

[English](README.md) | 简体中文

## 功能

在 250×122 横屏上显示文字，演示全刷和快刷。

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

首帧全刷，随后通过快刷更新状态和计数。

## 常见问题

电子纸刷新需要时间，全刷时会闪屏，并与快刷交替以减少残影。
