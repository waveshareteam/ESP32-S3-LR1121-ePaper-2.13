# 12 — LoRaWAN Class C

[English](README.md) | 简体中文

## 功能

周期发送上行数据，同时持续接收 Class C 异步下行。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

按 [Arduino 环境说明](../README_ZH.md)配置，打开 `12_LoRaWAN_Class_C.ino` 并上传；串口监视器设置为 115200 波特率。 上传前填写本示例的配置及凭据头文件。

## 预期现象

串口和电子纸显示上行及 Class C 下行结果。

## 常见问题

确认网关频段、激活方式及密钥一致；更换 ABP 会话时同步处理服务器帧计数器。
