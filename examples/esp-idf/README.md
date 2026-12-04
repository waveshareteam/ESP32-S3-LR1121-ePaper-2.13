# ESP32-S3-LR1121-ePaper-2.13 ESP-IDF Examples

English | [简体中文](README_ZH.md)

## Development environment

Install an ESP-IDF stable version listed on the product homepage for the ESP32-S3 target, 16 MB Flash and 8 MB OPI PSRAM; see the [version matrix](../../README.md).

## Board preparation

The projects use `waveshare/waveshare_boards` and `esp_board_manager`, selecting `esp32_s3_lr1121_epaper_2_13`. Once the board is published, run these commands from an example directory in an activated ESP-IDF terminal (Linux Bash):

```bash
python -m pip install esp-bmgr-assist
idf.py bmgr -l
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

The published board component does not yet include this board; obtain the matching board definition and install it under the downloaded component's `boards/` directory using its development workflow before selecting it. Listing boards alone does not generate board code.

## Examples

| Example |
| --- |
| [01_ws2812_led](01_ws2812_led/README.md) |
| [02_i2c_scan](02_i2c_scan/README.md) |
| [03_epaper_2_13](03_epaper_2_13/README.md) |
| [04_bat_axp2602](04_bat_axp2602/README.md) |
| [05_rtc_pcf85063](05_rtc_pcf85063/README.md) |
| [06_lr1121_pingpong](06_lr1121_pingpong/README.md) |
| [07_sd_card](07_sd_card/README.md) |
| [08_deep_sleep](08_deep_sleep/README.md) |
| [09_comprehensive_demo](09_comprehensive_demo/README.md) |
| [10_lr1121_lorawan](10_lr1121_lorawan/README.md) |
| [11_LoRaWAN_ABP](11_LoRaWAN_ABP/README.md) |
| [12_LoRaWAN_Class_C](12_LoRaWAN_Class_C/README.md) |
| [13_LoRaWAN_Multicast](13_LoRaWAN_Multicast/README.md) |

## Usage notes

LoRaWAN examples ship with placeholder credentials; create local credential headers as described in each example and match the radio region to the hardware, antenna and server. microSD examples use FAT32; configure comprehensive-demo Wi-Fi in `main/app_config.h`.

The visible display is 122 x 250 pixels (250 x 122 landscape); e-paper refreshes occupy the SPI bus shared with the radio.
