# 13 — LoRaWAN multicast

English | [简体中文](README_ZH.md)

## Function

Receive multicast downlinks using a configured Class C group.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Follow the [Arduino setup](../README.md), open `13_LoRaWAN_Multicast.ino` and upload it. Open Serial Monitor at 115200 baud. Fill the example configuration/credentials header before uploading.

## Expected result

The log and e-paper report unicast and multicast reception separately.

## FAQ

Match the gateway region, device activation method and keys; reset server counters when replacing an ABP session.
