# 07 — microSD 存储卡

[English](README.md) | 简体中文

## 功能

通过 1-bit SDMMC 挂载 FAT32 microSD 卡，验证文件读写。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 插入 FAT32 microSD 卡。

## 怎么运行

按 [Arduino 环境说明](../README_ZH.md)配置，打开 `07_sd_card.ino` 并上传；串口监视器设置为 115200 波特率。 示例专用配置见[详细说明](USAGE.md)。

## 预期现象

串口和电子纸显示挂载及文件读写校验结果。

## 常见问题

使用 FAT32 格式，读写过程中不要拔出存储卡。
