# 13 — LoRaWAN multicast

English | [简体中文](README_ZH.md)

## Function

Receive multicast downlinks using a configured Class C group.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Copy `main/lorawan_secrets.h.example` to `main/lorawan_secrets.h`, fill the credentials, and review `main/multicast_config.h` before building.

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The log and e-paper report unicast and multicast reception separately.

## FAQ

Configure the multicast group on both device and server; this example uses a static Class C group and does not implement FUOTA or remote multicast setup.
