# 03 — 电子纸显示

[English](README.md) | 简体中文

## 功能

在 250×122 横屏上显示文字，演示全刷和快刷。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。

## 怎么运行

加载 ESP-IDF 环境，按[板型准备说明](../README_ZH.md#board-manager)补入板型。在本示例目录执行（Ubuntu Bash）：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` 示例专用配置见[详细说明](USAGE.md)。

## 预期现象

首帧全刷，随后通过快刷更新状态和计数。

## 常见问题

若屏幕无显示，检查 GPIO38 外设电源和 2.13 寸面板配置。
