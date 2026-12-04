<div align="center">
  <h1>ESP32-S3-LR1121-ePaper-2.13</h1>
  <p><strong>ESP32-S3 2.13 英寸电子纸与 LR1121 无线开发板</strong></p>
  <p><a href="README.md">English</a> | <strong>简体中文</strong></p>
  <p>
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/actions/workflows/build.yml"><img alt="构建" src="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/actions/workflows/build.yml/badge.svg"></a>
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest"><img alt="最新版本" src="https://img.shields.io/github/v/release/waveshareteam/esp32-s3-lr1121-epaper-2.13"></a>
    <a href="LICENSE"><img alt="许可证" src="https://img.shields.io/github/license/waveshareteam/esp32-s3-lr1121-epaper-2.13"></a>
  </p>
  <p>
    <a href="https://www.waveshare.com/catalogsearch/result/?q=ESP32-S3-LR1121-ePaper-2.13">🛒 产品</a> &middot;
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest">📦 固件</a> &middot;
    <a href="examples/esp-idf/">🧩 ESP-IDF</a> &middot;
    <a href="examples/arduino/examples/">🔧 Arduino</a> &middot;
    <a href="hardware/">📖 文档</a>
  </p>
  <p><img src="docs/images/esp32-s3-lr1121-epaper-2.13.jpg" alt="ESP32-S3-LR1121-ePaper-2.13 产品实物图" width="500"></p>
</div>

---

## ✨ 概述

ESP32-S3 + LR1121 无线开发板，配备黑白电子纸、电量计、RTC、RGB LED 和 microSD 插槽。本仓库提供 ESP-IDF、Arduino 示例及硬件资料。

| 功能 | 器件或接口 |
| --- | --- |
| MCU | ESP32-S3-WROOM-1-N16R8 |
| 存储器 | 16 MB Flash，8 MB OPI PSRAM |
| 显示 | 2.13 英寸黑白电子纸，122 × 250 像素（横屏 250 × 122），SPI |
| 无线 | LR1121，共享 SPI |
| 电量计 / RTC | AXP2602 / PCF85063A，I2C |
| 其他 | WS2812 RGB LED、1-bit SDMMC microSD、BOOT 和 KEY 按键 |

## 📦 快速开始

已发布的示例固件可从[版本页面](https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest)下载；也可按下方开发环境说明从源码运行。

1. 下载所需示例和框架版本对应的 `*-combined.zip`。
2. 解压后通过 `python -m pip install esptool` 安装 esptool。
3. 通过 USB 连接开发板。
4. Windows 运行 `flash_combined.bat COMx`，Linux 运行 `./flash_combined.sh PORT`（将 `PORT` 替换为实际串口）。
5. 如果开发板未自动重启，请手动复位。

出厂固件（恢复开箱演示）：在 [`firmware`](firmware/) 目录下载文件名带 `FactoryOnly`、且与开发板 HF 或 LF 型号对应的文件。通过 USB 连接开发板，按[出厂固件烧录与使用说明](firmware/README_ZH.md)整片擦除 Flash 后，从 `0x0` 烧录该 BIN。

## 🧪 示例

### ESP-IDF

| 示例 | 主要功能 |
| --- | --- |
| [01_ws2812_led](examples/esp-idf/01_ws2812_led/README_ZH.md) | RGB 彩灯 |
| [02_i2c_scan](examples/esp-idf/02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper_2_13](examples/esp-idf/03_epaper_2_13/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](examples/esp-idf/04_bat_axp2602/README_ZH.md) | 电量计 |
| [05_rtc_pcf85063](examples/esp-idf/05_rtc_pcf85063/README_ZH.md) | 实时时钟 |
| [06_lr1121_pingpong](examples/esp-idf/06_lr1121_pingpong/README_ZH.md) | LoRa 点对点通信 |
| [07_sd_card](examples/esp-idf/07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](examples/esp-idf/08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](examples/esp-idf/09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](examples/esp-idf/10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/esp-idf/11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/esp-idf/12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/esp-idf/13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |

### Arduino

| 示例 | 主要功能 |
| --- | --- |
| [01_ws2812_led](examples/arduino/examples/01_ws2812_led/README_ZH.md) | RGB 彩灯 |
| [02_i2c_scan](examples/arduino/examples/02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper](examples/arduino/examples/03_epaper/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](examples/arduino/examples/04_bat_axp2602/README_ZH.md) | 电量计 |
| [05_rtc_pcf85063](examples/arduino/examples/05_rtc_pcf85063/README_ZH.md) | 实时时钟 |
| [06_lr1121_pingpong](examples/arduino/examples/06_lr1121_pingpong/README_ZH.md) | LoRa 点对点通信 |
| [07_sd_card](examples/arduino/examples/07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](examples/arduino/examples/08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](examples/arduino/examples/09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](examples/arduino/examples/10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/arduino/examples/11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/arduino/examples/12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/arduino/examples/13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |

草图使用的库随仓库提供，位于 [`examples/arduino/libraries`](examples/arduino/libraries/)。

## 🛠️ 开发环境

| 开发框架 | 版本 | 示例数 |
| --- | --- | ---: |
| ESP-IDF | `v5.5.6`, `v6.1` | 13 |
| Arduino-ESP32 | `3.3.11` | 13 |

环境安装和运行步骤见 [ESP-IDF 说明](examples/esp-idf/README_ZH.md)与 [Arduino 说明](examples/arduino/README_ZH.md)。

## 📚 资料

- [原理图](hardware/schematic/)
- [机械资料（尺寸图和 3D 模型）](hardware/mechanical/)
- [官网产品检索](https://www.waveshare.com/catalogsearch/result/?q=ESP32-S3-LR1121-ePaper-2.13)
- [ESP32 入门教程](https://docs.waveshare.net/ESP32-Tutorials-Intro/)

## 🤝 支持

- 产品使用、硬件或订单问题：[微雪技术支持](https://docs.waveshare.net/support/)。

## 📄 许可证

第一方代码采用 Apache License 2.0，详见 [LICENSE](LICENSE)；随附库和字体保留各自的许可证。
