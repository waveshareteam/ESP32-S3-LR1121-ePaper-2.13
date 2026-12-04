# 11 — LoRaWAN ABP

[English](README.md) | 简体中文

## 功能

通过 ABP 激活 Class A LoRaWAN 会话，并保存帧计数器。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

上传前填写 `abp_credentials.h`，并将草图无线参数设为与网络一致。

按[Arduino 环境说明](../../README_ZH.md)设置开发板，打开 `11_LoRaWAN_ABP.ino` 后验证并上传；串口监视器设为 115200 波特。

## 预期现象

串口报告会话激活及上下行通信结果。

## 常见问题

设备和服务器使用一致的 ABP 会话密钥与区域设置；更换会话时同步帧计数器。
