# 07 — microSD card

English | [简体中文](README_ZH.md)

## Function

Mount a FAT32 microSD card using 1-bit SDMMC and verify file writing and reading. It writes, verifies and removes `/ws_sd/test.txt`.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Insert a FAT32 microSD card.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The log and e-paper report the card mount and file verification results.

## FAQ

The test does not format the card and refuses to overwrite an existing test file; reset or power loss may leave the test file behind.
