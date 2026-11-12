# 03 — E-paper display

English | [简体中文](README_ZH.md)

## Function

Render text on the 250 x 122 landscape display with full and fast updates.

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

The first frame uses a full refresh; status counters then update with fast refresh.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
