# 10 — LoRaWAN OTAA

[English](README.md) | 简体中文

## 功能

通过 OTAA 加入 LoRaWAN 网络，收发 Class A 应用数据。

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

填写有效凭据后，串口报告入网及上行结果。

## 常见问题

区域和密钥须与网关、服务器一致；占位凭据会使程序停留在配置状态。
