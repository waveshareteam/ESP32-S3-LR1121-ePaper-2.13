# ESP32-S3-LR1121-ePaper-2.13 Arduino 示例

[English](README.md) | 简体中文

## 环境

安装 Arduino IDE 2.x，在“首选项”中将项目的 `examples/arduino` 目录设为项目文件夹位置，重启 IDE；其中 `libraries/` 已包含所需本地库。开发板管理器使用 Espressif 的 ESP32 **3.3.11**：

```text
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

## 开发板设置

| 设置 | 值 |
| --- | --- |
| 开发板 | ESP32S3 Dev Module |
| USB CDC On Boot | Enabled |
| USB Mode | Hardware CDC and JTAG |
| Flash Size | 16MB (128Mb) |
| PSRAM | OPI PSRAM |
| Partition Scheme | 16M Flash (3MB APP/9.9MB FATFS) |

## 示例

| 示例 | 功能 |
| --- | --- |
| [01_ws2812_led](examples/01_ws2812_led/README_ZH.md) | WS2812 彩灯 |
| [02_i2c_scan](examples/02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper](examples/03_epaper/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](examples/04_bat_axp2602/README_ZH.md) | AXP2602 电量计 |
| [05_rtc_pcf85063](examples/05_rtc_pcf85063/README_ZH.md) | PCF85063A 时钟 |
| [06_lr1121_pingpong](examples/06_lr1121_pingpong/README_ZH.md) | LR1121 点对点通信 |
| [07_sd_card](examples/07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](examples/08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](examples/09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](examples/10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |

## 运行

打开相应示例的 `.ino` 文件，校验后上传，串口监视器设置为 115200 波特率。库默认选择 `WAVESHARE_EPAPER_213`，横屏尺寸为 250×122，显存为 4000 字节。

SD 示例需使用 FAT32 卡；LoRaWAN 示例需先填写网络参数和凭据。综合示例的 Wi-Fi 设置在 `app_config.h` 中。
