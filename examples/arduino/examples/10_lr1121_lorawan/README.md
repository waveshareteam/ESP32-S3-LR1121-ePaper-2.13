# 10 — LoRaWAN OTAA

English | [简体中文](README_ZH.md)

## Function

Join a LoRaWAN network with OTAA and exchange Class A application data.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Follow the [Arduino setup](../README.md), open `10_lr1121_lorawan.ino` and upload it. Open Serial Monitor at 115200 baud. Fill the example configuration/credentials header before uploading.

## Expected result

After valid credentials are configured, the log reports join and uplink results.

## FAQ

Match the gateway region, device activation method and keys; reset server counters when replacing an ABP session.
