# 01 — WS2812 彩灯

[English](README.md) | 简体中文

## 功能

依次显示红、绿、蓝，并循环执行彩色呼吸灯效果。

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

板载彩灯按顺序变色，随后循环呼吸。

## 常见问题

板载 RGB LED 与外设共用受控电源，示例先使能供电再驱动 LED。
