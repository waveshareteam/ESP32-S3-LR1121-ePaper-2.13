# 03 — E-paper display

English | [简体中文](README_ZH.md)

## Function

Render text on the 250 x 122 landscape display with full and fast updates.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Follow the [Arduino setup](../README.md), open `03_epaper.ino` and upload it. Open Serial Monitor at 115200 baud.

## Expected result

The first frame uses a full refresh; status counters then update with fast refresh.

## FAQ

If the display remains blank, check GPIO38 peripheral power and the 2.13-inch panel selection.
