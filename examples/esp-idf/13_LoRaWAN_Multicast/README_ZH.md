# 13 — LoRaWAN 组播

[English](README.md) | 简体中文

## 功能

使用配置好的 Class C 组播组接收下行。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

编译前将 `main/lorawan_secrets.h.example` 复制为 `main/lorawan_secrets.h`，填写凭据并检查 `main/multicast_config.h`。

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸分别显示单播及组播接收结果。

## 常见问题

设备与服务器须配置相同的组播组；示例使用静态 Class C 组播，不提供 FUOTA 或远程组播建组。
