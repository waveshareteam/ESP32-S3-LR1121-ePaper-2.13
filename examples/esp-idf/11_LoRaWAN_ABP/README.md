# 11 — LoRaWAN ABP

English | [简体中文](README_ZH.md)

## Function

Activate a Class A LoRaWAN session using ABP and preserve frame counters.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Copy `main/abp_credentials.h.example` to `main/abp_credentials.h`, fill the session credentials, and review `main/abp_config.h` before building.

Complete the [ESP-IDF environment and board setup](../README.md#board-preparation), then run from this example directory:

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

## Expected result

The serial log reports session activation and uplink/downlink activity.

## FAQ

The default ESP-IDF deployment uses EU868 868.1 MHz/DR3 and LoRaWAN 1.0.x ABP; keep server/device session keys and frame counters synchronized.
