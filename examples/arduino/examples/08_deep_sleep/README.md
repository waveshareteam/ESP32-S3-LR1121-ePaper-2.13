# 08 — Deep sleep

English | [简体中文](README_ZH.md)

## Function

Shut down peripherals and enter deep sleep with timer or BOOT-button wake.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Follow the [Arduino setup](../../README.md), open `08_deep_sleep.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The board displays the sleep state and restarts after a configured wake event.

## FAQ

Wake occurs after 600 seconds or a low level on BOOT; release BOOT before sleep, and inspect the serial log if sleep preparation is aborted.
