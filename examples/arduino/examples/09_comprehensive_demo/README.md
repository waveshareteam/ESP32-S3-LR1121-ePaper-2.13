# 09 — Comprehensive demo

English | [简体中文](README_ZH.md)

## Function

Run peripheral self-tests, Wi-Fi/BLE and LoRa communication with button-controlled sleep.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests. Insert a FAT32 microSD card.

## How to run

Follow the [Arduino setup](../README.md), open `09_comprehensive_demo.ino` and upload it. Open Serial Monitor at 115200 baud. See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

The e-paper shows test results and runtime status; the serial log provides details.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
