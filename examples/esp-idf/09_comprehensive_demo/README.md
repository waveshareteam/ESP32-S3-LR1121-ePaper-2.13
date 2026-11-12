# 09 — Comprehensive demo

English | [简体中文](README_ZH.md)

## Function

Run peripheral self-tests, Wi-Fi/BLE and LoRa communication with button-controlled sleep.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests. Insert a FAT32 microSD card.

## How to run

Load an ESP-IDF environment, then complete the [board preparation](../README.md#board-manager-integration). Run from this example directory (Ubuntu Bash):

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

The e-paper shows test results and runtime status; the serial log provides details.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
