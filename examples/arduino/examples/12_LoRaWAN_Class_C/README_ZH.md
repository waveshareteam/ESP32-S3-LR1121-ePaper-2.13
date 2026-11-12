# 12 — LoRaWAN Class C

[English](README.md) | 简体中文

## 功能

周期发送上行数据，同时持续接收 Class C 异步下行。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

上传前填写 `lorawan_credentials.h`，并将草图无线参数设为与网络一致。

按[Arduino 环境说明](../../README_ZH.md)设置开发板，打开 `12_LoRaWAN_Class_C.ino` 后验证并上传；串口监视器设为 115200 波特。

## 预期现象

串口和电子纸显示上行及 Class C 下行结果。

## 常见问题

Class C 在两次发射之间持续接收，需要稳定供电并匹配服务器 RX2 设置。
