# 05 — PCF85063A RTC

English | [简体中文](README_ZH.md)

## Function

Read the calendar and time from the onboard RTC.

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

The serial log and e-paper show the RTC time.

## FAQ

The RTC must contain a valid date and time; the example initializes an invalid clock to 2026-01-01 12:00:00.
