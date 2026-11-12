# 07 — microSD 存储卡

[English](README.md) | 简体中文

## 功能

通过 1-bit SDMMC 挂载 FAT32 microSD 卡，验证文件读写。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 插入 FAT32 microSD 卡。

## 怎么运行

加载 ESP-IDF 环境，按[板型准备说明](../README_ZH.md#board-manager)补入板型。在本示例目录执行（Ubuntu Bash）：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` 示例专用配置见[详细说明](USAGE.md)。

## 预期现象

串口和电子纸显示挂载及文件读写校验结果。

## 常见问题

使用 FAT32 格式，读写过程中不要拔出存储卡。
