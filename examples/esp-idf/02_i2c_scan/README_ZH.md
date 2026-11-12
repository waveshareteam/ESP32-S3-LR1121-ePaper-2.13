# 02 — I²C 扫描

[English](README.md) | 简体中文

## 功能

扫描共享 I²C 总线上的 RTC 和电量计。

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

串口报告 PCF85063A 地址 0x51 和 AXP2602 地址 0x62。

## 常见问题

若缺少设备，检查电量计供电及 I²C 连接。
