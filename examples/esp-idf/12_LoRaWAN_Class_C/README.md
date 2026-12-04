# 12 — LoRaWAN Class C

English | [简体中文](README_ZH.md)

## Function

Receive asynchronous Class C downlinks while sending periodic uplinks.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Copy `main/lorawan_secrets.h.example` to `main/lorawan_secrets.h`, fill the credentials, and review `main/lorawan_config.h` before building.

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The log and e-paper show uplink activity and received Class C downlinks.

## FAQ

Class C requires continuous power and matching server RX2/RXC settings; the ESP-IDF example uses LoRaWAN 1.1 OTAA with an EU868 single-channel deployment.
