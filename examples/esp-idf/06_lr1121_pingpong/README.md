# 06 — LR1121 ping-pong

English | [简体中文](README_ZH.md)

## Function

Exchange LoRa PING/PONG packets between two boards.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use two boards and matching antennas/radio settings.

## How to run

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

Transmit and receive results appear in the serial log and on the e-paper.

## FAQ

Both boards need matching frequency and modem parameters and suitable antennas; use the frequency band supported by your board.
