# 09 — Comprehensive demo

English | [简体中文](README_ZH.md)

## Function

Run peripheral self-tests, Wi-Fi/BLE and LoRa communication with button-controlled sleep.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery and insert a FAT32 microSD card for the corresponding tests.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The e-paper shows test results and runtime status; the serial log provides details.

## FAQ

Configure Wi-Fi and radio parameters in `main/app_config.h`; KEY single-click sends LoRa, KEY double-click clears the display, and BOOT double-click enters sleep.
