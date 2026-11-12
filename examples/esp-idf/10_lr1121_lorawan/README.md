# 10 — LoRaWAN OTAA

English | [简体中文](README_ZH.md)

## Function

Join a LoRaWAN network with OTAA and exchange Class A application data.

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

After valid credentials are configured, the log reports join and uplink results.

## FAQ

The configured region and keys must match the gateway and server; placeholder credentials keep the application in its configuration state.
