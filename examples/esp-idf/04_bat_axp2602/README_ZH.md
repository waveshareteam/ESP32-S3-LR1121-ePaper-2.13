# 04 — AXP2602 电量计

[English](README.md) | 简体中文

## 功能

读取电池电压、电流、电量和温度。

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

串口和电子纸显示电池测量数据。

## 常见问题

连接兼容电池后读取电池数据；可通过 `idf.py menuconfig` 设置上报间隔和 IRQ 选项。
