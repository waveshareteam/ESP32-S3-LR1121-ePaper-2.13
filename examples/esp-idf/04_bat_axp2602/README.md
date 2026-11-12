# 04 — AXP2602 battery gauge

English | [简体中文](README_ZH.md)

## Function

Read battery voltage, current, charge level and temperature.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Load an ESP-IDF environment, then complete the [board preparation](../README.md#board-manager-integration). Run from this example directory (Ubuntu Bash):

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

Battery readings appear in the serial log and on the e-paper.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
