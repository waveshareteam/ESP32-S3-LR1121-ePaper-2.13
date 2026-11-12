# 08 — Deep sleep

English | [简体中文](README_ZH.md)

## Function

Shut down peripherals and enter deep sleep with timer or BOOT-button wake.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Load an ESP-IDF environment, then complete the [board preparation](../README.md#board-manager-integration). Run from this example directory (Ubuntu Bash):

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The board displays the sleep state and restarts after a configured wake event.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
