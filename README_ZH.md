# ESP32-S3-LR1121-ePaper-2.13

[English](README.md) | 简体中文

ESP32-S3 + LR1121 无线开发板，配备 2.13 寸黑白电子纸、AXP2602 电量计、PCF85063A RTC、WS2812 和 microSD 插槽。

## 硬件

| 硬件 | 参数 |
| --- | --- |
| 模组 | ESP32-S3-WROOM-1-N16R8，16 MB Flash / 8 MB OPI PSRAM |
| 电子纸 | 122×250，横屏 250×122，1 bit 黑白 |
| 共享 SPI | SCK=40，MOSI=45，MISO=46 |
| 屏幕控制 | BUSY=8，RST=9，DC=17，CS=18，电源使能=38（高有效） |
| LR1121 | DIO1=6，RST=39，BUSY=41，NSS=42；DIO7/8 未接主控 |
| I²C | SDA=13，SCL=14；RTC=0x51，AXP2602=0x62 |
| 其他 | RTC INT=7，WS2812=21，SD CMD/D0/CLK=10/11/12，BOOT/KEY=0/1 |

## 示例

### ESP-IDF

[环境与运行说明](examples/esp-idf/README_ZH.md)

| 示例 | 功能 |
| --- | --- |
| [01_ws2812_led](examples/esp-idf/01_ws2812_led/README_ZH.md) | WS2812 彩灯 |
| [02_i2c_scan](examples/esp-idf/02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper_2_13](examples/esp-idf/03_epaper_2_13/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](examples/esp-idf/04_bat_axp2602/README_ZH.md) | AXP2602 电量计 |
| [05_rtc_pcf85063](examples/esp-idf/05_rtc_pcf85063/README_ZH.md) | PCF85063A 时钟 |
| [06_lr1121_pingpong](examples/esp-idf/06_lr1121_pingpong/README_ZH.md) | LR1121 点对点通信 |
| [07_sd_card](examples/esp-idf/07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](examples/esp-idf/08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](examples/esp-idf/09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](examples/esp-idf/10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/esp-idf/11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/esp-idf/12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/esp-idf/13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |
### Arduino

[环境与运行说明](examples/arduino/README_ZH.md)

| 示例 | 功能 |
| --- | --- |
| [01_ws2812_led](examples/arduino/01_ws2812_led/README_ZH.md) | WS2812 彩灯 |
| [02_i2c_scan](examples/arduino/02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper](examples/arduino/03_epaper/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](examples/arduino/04_bat_axp2602/README_ZH.md) | AXP2602 电量计 |
| [05_rtc_pcf85063](examples/arduino/05_rtc_pcf85063/README_ZH.md) | PCF85063A 时钟 |
| [06_lr1121_pingpong](examples/arduino/06_lr1121_pingpong/README_ZH.md) | LR1121 点对点通信 |
| [07_sd_card](examples/arduino/07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](examples/arduino/08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](examples/arduino/09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](examples/arduino/10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/arduino/11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/arduino/12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/arduino/13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |

## 资料

- [原理图](hardware/schematics/ESP32-S3-LR1121-ePaper-2.13-Schematics.pdf)
- [外形尺寸](hardware/mechanical/ESP32-S3-LR1121-ePaper-2.13-外形尺寸图-20261016.pdf)
