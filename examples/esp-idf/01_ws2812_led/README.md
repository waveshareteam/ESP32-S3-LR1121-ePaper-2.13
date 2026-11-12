# 01 — WS2812 LED

English | [简体中文](README_ZH.md)

## Function

Cycle the onboard RGB LED through red, green, blue and breathing effects.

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

The onboard LED changes color and brightness.

## FAQ

The RGB LED supply must be enabled through GPIO38.
