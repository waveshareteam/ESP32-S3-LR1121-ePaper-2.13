# 02 — I2C scan

English | [简体中文](README_ZH.md)

## Function

Scan the shared I2C bus for the RTC and battery gauge.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Follow the [Arduino setup](../../README.md), open `02_i2c_scan.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The serial log reports PCF85063A at 0x51 and AXP2602 at 0x62.

## FAQ

The expected onboard addresses are 0x51 and 0x62; check peripheral power if either device is missing.
