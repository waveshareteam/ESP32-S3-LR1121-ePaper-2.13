# 09 — Comprehensive demo

English | [简体中文](README_ZH.md)

## Function

Run peripheral self-tests, Wi-Fi/BLE and LoRa communication with button-controlled sleep.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery and insert a FAT32 microSD card for the corresponding tests.

## How to run

Follow the [Arduino setup](../../README.md), open `09_comprehensive_demo.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The e-paper shows test results and runtime status; the serial log provides details.

## FAQ

Configure Wi-Fi and radio parameters in `app_config.h`; KEY single-click sends LoRa, KEY double-click clears the display, and BOOT double-click enters sleep.
