# 09 — 综合示例

[English](README.md) | 简体中文

## 功能

执行外设自检、Wi-Fi/BLE 和 LoRa 通信，并通过按键控制休眠。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 电池测试需连接匹配的电池。 插入 FAT32 microSD 卡。

## 怎么运行

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

电子纸显示自检结果及运行状态，串口提供详细信息。

## 常见问题

在 `main/app_config.h` 配置 Wi-Fi 和无线参数；KEY 单击发送 LoRa、双击全刷白屏，BOOT 双击休眠。
