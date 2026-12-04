# 11 — LoRaWAN ABP

[English](README.md) | 简体中文

## 功能

通过 ABP 激活 Class A LoRaWAN 会话，并保存帧计数器。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

编译前将 `main/abp_credentials.h.example` 复制为 `main/abp_credentials.h`，填写会话凭据并检查 `main/abp_config.h`。

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口报告会话激活及上下行通信结果。

## 常见问题

ESP-IDF 默认使用 EU868 868.1 MHz/DR3 单信道和 LoRaWAN 1.0.x ABP；更换会话时同步服务器与设备的密钥和帧计数器。
