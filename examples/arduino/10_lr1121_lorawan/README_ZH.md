# 10 — LoRaWAN OTAA

[English](README.md) | 简体中文

## 功能

通过 OTAA 加入 LoRaWAN 网络，收发 Class A 应用数据。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

按 [Arduino 环境说明](../README_ZH.md)配置，打开 `10_lr1121_lorawan.ino` 并上传；串口监视器设置为 115200 波特率。 上传前填写本示例的配置及凭据头文件。

## 预期现象

填写有效凭据后，串口报告入网及上行结果。

## 常见问题

确认网关频段、激活方式及密钥一致；更换 ABP 会话时同步处理服务器帧计数器。
