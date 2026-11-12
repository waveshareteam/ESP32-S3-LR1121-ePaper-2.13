# 06 — LR1121 点对点通信

[English](README.md) | 简体中文

## 功能

两块开发板通过 LoRa 交换 PING/PONG 数据包。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 准备两块板及匹配的天线，保持射频参数一致。

## 怎么运行

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸显示发送、接收结果。

## 常见问题

两块板的频率和调制参数必须一致，并连接匹配天线；使用与板卡射频版本相符的频段。
