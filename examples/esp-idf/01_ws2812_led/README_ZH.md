# 01 — WS2812 彩灯

[English](README.md) | 简体中文

## 功能

依次显示红、绿、蓝，并循环执行彩色呼吸灯效果。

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

板载彩灯按顺序变色，随后循环呼吸。

## 常见问题

RGB 灯电源需要先通过 GPIO38 使能。
