# 10 — LoRaWAN OTAA

[English](README.md) | 简体中文

## 功能

通过 OTAA 加入 LoRaWAN 网络，收发 Class A 应用数据。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

上传前填写 `lorawan_credentials.h`，并将草图无线参数设为与网络一致。

按[Arduino 环境说明](../../README_ZH.md)设置开发板，打开 `10_lr1121_lorawan.ino` 后验证并上传；串口监视器设为 115200 波特。

## 预期现象

填写有效凭据后，串口报告入网及上行结果。

## 常见问题

区域和密钥须与网关、服务器一致；占位凭据会使程序停留在配置状态。
