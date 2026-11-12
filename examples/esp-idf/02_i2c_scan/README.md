# 02 — I2C scan

English | [简体中文](README_ZH.md)

## Function

Scan the shared I2C bus for the RTC and battery gauge.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The serial log reports PCF85063A at 0x51 and AXP2602 at 0x62.

## FAQ

The expected onboard addresses are 0x51 and 0x62; check peripheral power if either device is missing.
