# 12 — LoRaWAN Class C

English | [简体中文](README_ZH.md)

## Function

Receive asynchronous Class C downlinks while sending periodic uplinks.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Fill `lorawan_credentials.h` and match the sketch radio settings to your network before uploading.

Follow the [Arduino setup](../../README.md), open `12_LoRaWAN_Class_C.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The log and e-paper show uplink activity and received Class C downlinks.

## FAQ

Class C keeps the radio listening between transmissions; use continuous power and matching server RX2 settings.
