# 02 — I2C scan

English | [简体中文](README_ZH.md)

## Function

Scan the shared I2C bus for the RTC and battery gauge.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Load an ESP-IDF environment, then complete the [board preparation](../README.md#board-manager-integration). Run from this example directory (Ubuntu Bash):

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

The serial log reports PCF85063A at 0x51 and AXP2602 at 0x62.

## FAQ

Check the battery-gauge supply and I2C wiring if a device is missing.
