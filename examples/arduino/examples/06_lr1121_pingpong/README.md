# 06 — LR1121 ping-pong

English | [简体中文](README_ZH.md)

## Function

Exchange LoRa PING/PONG packets between two boards.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use two boards and matching antennas/radio settings.

## How to run

Follow the [Arduino setup](../../README.md), open `06_lr1121_pingpong.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

Transmit and receive results appear in the serial log and on the e-paper.

## FAQ

Both boards need matching frequency and modem parameters and suitable antennas; use the frequency band supported by your board.
