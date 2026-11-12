# 07 — microSD card

English | [简体中文](README_ZH.md)

## Function

Mount a FAT32 microSD card using 1-bit SDMMC and verify file writing and reading.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Insert a FAT32 microSD card.

## How to run

Follow the [Arduino setup](../README.md), open `07_sd_card.ino` and upload it. Open Serial Monitor at 115200 baud. See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

The log and e-paper report the card mount and file verification results.

## FAQ

Use FAT32 and do not remove the card during file operations.
