# 04 — AXP2602 battery gauge

English | [简体中文](README_ZH.md)

## Function

Read battery voltage, current, charge level and temperature.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Connect a compatible battery for battery-related tests.

## How to run

Follow the [Arduino setup](../README.md), open `04_bat_axp2602.ino` and upload it. Open Serial Monitor at 115200 baud.

## Expected result

Battery readings appear in the serial log and on the e-paper.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
