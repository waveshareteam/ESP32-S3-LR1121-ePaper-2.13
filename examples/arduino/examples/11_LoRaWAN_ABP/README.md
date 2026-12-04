# 11 — LoRaWAN ABP

English | [简体中文](README_ZH.md)

## Function

Activate a Class A LoRaWAN session using ABP and preserve frame counters.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Fill `abp_credentials.h` and match the sketch radio settings to your network before uploading.

Follow the [Arduino setup](../../README.md), open `11_LoRaWAN_ABP.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The serial log reports session activation and uplink/downlink activity.

## FAQ

Use matching ABP session keys and region settings on the device and server; synchronize frame counters when replacing a session.
