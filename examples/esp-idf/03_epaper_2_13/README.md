# 03 — E-paper display

English | [简体中文](README_ZH.md)

## Function

Render text on the 250 x 122 landscape display with full and fast updates.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The first frame uses a full refresh; status counters then update with fast refresh.

## FAQ

E-paper updates take time; full refreshes visibly flash the panel and are interleaved with fast updates to limit ghosting.
