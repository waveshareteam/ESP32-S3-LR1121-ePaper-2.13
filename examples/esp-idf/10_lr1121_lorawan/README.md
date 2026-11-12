# 10 — LoRaWAN OTAA

English | [简体中文](README_ZH.md)

## Function

Join a LoRaWAN network with OTAA and exchange Class A application data.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable. Use a LoRaWAN gateway and network server with matching region and credentials.

## How to run

Load an ESP-IDF environment, then complete the [board preparation](../README.md#board-manager-integration). Run from this example directory (Ubuntu Bash):

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
``` Fill the example configuration/credentials header before uploading. See [detailed instructions](USAGE.md) for example-specific settings.

## Expected result

After valid credentials are configured, the log reports join and uplink results.

## FAQ

Match the gateway region, device activation method and keys; reset server counters when replacing an ABP session.
