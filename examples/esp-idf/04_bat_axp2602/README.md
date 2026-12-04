# 04 — AXP2602 battery gauge

English | [简体中文](README_ZH.md)

## Function

Read battery voltage, current, charge level and temperature.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

Battery readings appear in the serial log and on the e-paper.

## FAQ

Connect a compatible battery for meaningful battery readings; configure the reporting interval and IRQ options in `idf.py menuconfig`.
