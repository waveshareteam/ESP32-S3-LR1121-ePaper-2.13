# ESP32-S3-LR1121-ePaper-2.13 ESP-IDF examples

English | [简体中文](README_ZH.md)

## Examples

| Example | Function |
| --- | --- |
| [01_ws2812_led](01_ws2812_led/README.md) | WS2812 LED |
| [02_i2c_scan](02_i2c_scan/README.md) | I2C scan |
| [03_epaper_2_13](03_epaper_2_13/README.md) | E-paper display |
| [04_bat_axp2602](04_bat_axp2602/README.md) | AXP2602 battery gauge |
| [05_rtc_pcf85063](05_rtc_pcf85063/README.md) | PCF85063A RTC |
| [06_lr1121_pingpong](06_lr1121_pingpong/README.md) | LR1121 ping-pong |
| [07_sd_card](07_sd_card/README.md) | microSD card |
| [08_deep_sleep](08_deep_sleep/README.md) | Deep sleep |
| [09_comprehensive_demo](09_comprehensive_demo/README.md) | Comprehensive demo |
| [10_lr1121_lorawan](10_lr1121_lorawan/README.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](11_LoRaWAN_ABP/README.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](12_LoRaWAN_Class_C/README.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](13_LoRaWAN_Multicast/README.md) | LoRaWAN multicast |

## Board Manager integration

All examples depend on the registry component `waveshare/waveshare_boards` with version constraint `"*"` and select `esp32_s3_lr1121_epaper_2_13`. Activate ESP-IDF and run from an example directory (Ubuntu Bash):

```bash
python -m pip install esp-bmgr-assist==0.8.3
idf.py bmgr -l
```

After dependency download, copy the prepared `esp32_s3_lr1121_epaper_2_13` directory from the separate `waveshare_boards` repository into this example's `managed_components/waveshare__waveshare_boards/boards/`. Then select, build and flash:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

Each example has independent downloaded dependencies and needs this board copy. Repeat the copy after deleting or downloading the component again. Downloaded components, generated board code, sdkconfig, lock files and build output stay local.

## Environment and display

The projects retain the reference ESP-IDF constraint `>=5.5.0,<6.3.0`; start with a stable 5.5 release. The target is ESP32-S3 with 16 MB Flash and 8 MB OPI PSRAM.

The panel has 122 x 250 visible pixels and a 250 x 122 landscape surface. Controller RAM uses 16 bytes per row, totaling 4000 bytes. Status examples start with a full refresh and insert another full refresh after at most ten fast updates; the deep-sleep example uses full updates.

## Configuration

Fill LoRaWAN configuration and credential headers before use. Configure the comprehensive demo's Wi-Fi in `main/app_config.h`; SD examples use a FAT32 microSD card over 1-bit SDMMC.
