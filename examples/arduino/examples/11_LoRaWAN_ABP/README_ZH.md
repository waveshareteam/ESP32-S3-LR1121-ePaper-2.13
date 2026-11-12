# 11 — LoRaWAN ABP

[English](README.md) | 简体中文

## 功能

通过 ABP 激活 Class A LoRaWAN 会话，并保存帧计数器。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 需要参数及凭据匹配的 LoRaWAN 网关和网络服务器。

## 怎么运行

按 [Arduino 环境说明](../README_ZH.md)配置，打开 `11_LoRaWAN_ABP.ino` 并上传；串口监视器设置为 115200 波特率。 上传前填写本示例的配置及凭据头文件。

## 预期现象

串口报告会话激活及上下行通信结果。

## 常见问题

确认网关频段、激活方式及密钥一致；更换 ABP 会话时同步处理服务器帧计数器。
