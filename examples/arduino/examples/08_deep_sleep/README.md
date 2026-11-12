# 08 — Deep sleep

English | [简体中文](README_ZH.md)

## Function

Shut down peripherals and enter deep sleep with timer or BOOT-button wake.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Follow the [Arduino setup](../README.md), open `08_deep_sleep.ino` and upload it. Open Serial Monitor at 115200 baud. See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

The board displays the sleep state and restarts after a configured wake event.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
