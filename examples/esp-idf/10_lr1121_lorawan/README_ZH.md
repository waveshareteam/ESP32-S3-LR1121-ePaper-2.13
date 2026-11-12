# 10 — LoRaWAN OTAA

[English](README.md) | 简体中文

## 功能

通过 OTAA 加入 LoRaWAN 网络，收发 Class A 应用数据。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

加载 ESP-IDF 环境，按[板型准备说明](../README_ZH.md#board-manager)补入板型。在本示例目录执行（Ubuntu Bash）：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` 上传前填写本示例的配置及凭据头文件。 示例专用配置见[详细说明](USAGE.md)。

## 预期现象

填写有效凭据后，串口报告入网及上行结果。

## 常见问题

确认网关频段、激活方式及密钥一致；更换 ABP 会话时同步处理服务器帧计数器。
