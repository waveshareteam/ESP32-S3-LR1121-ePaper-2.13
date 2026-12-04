# 07 — microSD card

English | [简体中文](README_ZH.md)

## Function

Mount a FAT32 microSD card using 1-bit SDMMC and verify file writing and reading. It writes, verifies and removes `/waveshare_sd_test/roundtrip.txt`.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Insert a FAT32 microSD card.

## How to run

Follow the [Arduino setup](../../README.md), open `07_sd_card.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The log and e-paper report the card mount and file verification results.

## FAQ

The test does not format the card and refuses to overwrite an existing test file; reset or power loss may leave the test file behind.
