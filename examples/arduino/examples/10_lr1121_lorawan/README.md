# 10 — LoRaWAN OTAA

English | [简体中文](README_ZH.md)

## Function

Join a LoRaWAN network with OTAA and exchange Class A application data.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Fill `lorawan_credentials.h` and match the sketch radio settings to your network before uploading.

Follow the [Arduino setup](../../README.md), open `10_lr1121_lorawan.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

After valid credentials are configured, the log reports join and uplink results.

## FAQ

The configured region and keys must match the gateway and server; placeholder credentials keep the application in its configuration state.
