# 11 — LoRaWAN ABP

English | [简体中文](README_ZH.md)

## Function

Activate a Class A LoRaWAN session using ABP and preserve frame counters.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Follow the [Arduino setup](../README.md), open `11_LoRaWAN_ABP.ino` and upload it. Open Serial Monitor at 115200 baud. Fill the example configuration/credentials header before uploading.

## Expected result

The serial log reports session activation and uplink/downlink activity.

## FAQ

Match the gateway region, device activation method and keys; reset server counters when replacing an ABP session.
