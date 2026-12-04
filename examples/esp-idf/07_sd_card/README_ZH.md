# 07 — microSD 存储卡

[English](README.md) | 简体中文

## 功能

通过 1-bit SDMMC 挂载 FAT32 microSD 卡，验证文件读写。 测试文件为 `/ws_sd/test.txt`，读写校验后清理。

## 硬件需求

ESP32-S3-LR1121-ePaper-2.13 开发板和 USB 数据线。 插入 FAT32 microSD 卡。

## 怎么运行

先完成[ESP-IDF 环境与板型准备](../README_ZH.md#板型准备)，在本示例目录运行：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## 预期现象

串口和电子纸显示挂载及文件读写校验结果。

## 常见问题

程序不会格式化存储卡，也不会覆盖已有测试文件；复位或掉电可能留下测试文件。
