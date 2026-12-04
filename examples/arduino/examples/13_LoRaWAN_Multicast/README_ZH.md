# 13 — LoRaWAN 组播

[English](README.md) | 简体中文

## 功能

使用配置好的 Class C 组播组接收下行。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

上传前填写 `multicast_credentials.h`，并将草图无线参数设为与网络一致。

按[Arduino 环境说明](../../README_ZH.md)设置开发板，打开 `13_LoRaWAN_Multicast.ino` 后验证并上传；串口监视器设为 115200 波特。

## 预期现象

串口和电子纸分别显示单播及组播接收结果。

## 常见问题

设备与服务器须配置相同的组播组；示例使用静态 Class C 组播，不提供 FUOTA 或远程组播建组。
