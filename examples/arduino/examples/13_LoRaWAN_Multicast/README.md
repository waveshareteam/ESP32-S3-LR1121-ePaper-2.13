# 13 — LoRaWAN multicast

English | [简体中文](README_ZH.md)

## Function

Receive multicast downlinks using a configured Class C group.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Fill `multicast_credentials.h` and match the sketch radio settings to your network before uploading.

Follow the [Arduino setup](../../README.md), open `13_LoRaWAN_Multicast.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The log and e-paper report unicast and multicast reception separately.

## FAQ

Configure the multicast group on both device and server; this example uses a static Class C group and does not implement FUOTA or remote multicast setup.
