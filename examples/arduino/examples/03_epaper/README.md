# 03 — E-paper display

English | [简体中文](README_ZH.md)

## Function

Render text on the 250 x 122 landscape display with full and fast updates.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Follow the [Arduino setup](../../README.md), open `03_epaper.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The first frame uses a full refresh; status counters then update with fast refresh.

## FAQ

E-paper updates take time; full refreshes visibly flash the panel and are interleaved with fast updates to limit ghosting.
