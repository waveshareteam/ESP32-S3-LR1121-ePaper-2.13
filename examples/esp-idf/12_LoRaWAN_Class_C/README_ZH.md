# 12 — LoRaWAN Class C

[English](README.md) | 简体中文

## 功能

周期发送上行数据，同时持续接收 Class C 异步下行。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

编译前将 `main/lorawan_secrets.h.example` 复制为 `main/lorawan_secrets.h`，填写凭据并检查 `main/lorawan_config.h`。

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸显示上行及 Class C 下行结果。

## 常见问题

Class C 需要持续供电，并匹配服务器 RX2/RXC 设置；ESP-IDF 示例使用 LoRaWAN 1.1 OTAA 和 EU868 单信道部署。
