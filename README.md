<div align="center">
  <h1>ESP32-S3-LR1121-ePaper-2.13</h1>
  <p><strong>ESP32-S3 2.13-inch e-paper and LR1121 wireless development board</strong></p>
  <p><strong>English</strong> | <a href="README_ZH.md">简体中文</a></p>
  <p>
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/actions/workflows/build.yml"><img alt="Build" src="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/actions/workflows/build.yml/badge.svg"></a>
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/waveshareteam/esp32-s3-lr1121-epaper-2.13"></a>
    <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/waveshareteam/esp32-s3-lr1121-epaper-2.13"></a>
  </p>
  <p>
    <a href="https://www.waveshare.com/catalogsearch/result/?q=ESP32-S3-LR1121-ePaper-2.13">🛒 Product</a> &middot;
    <a href="https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest">📦 Firmware</a> &middot;
    <a href="examples/esp-idf/">🧩 ESP-IDF</a> &middot;
    <a href="examples/arduino/examples/">🔧 Arduino</a> &middot;
    <a href="hardware/">📖 Documentation</a>
  </p>
  <p><img src="docs/images/esp32-s3-lr1121-epaper-2.13.jpg" alt="ESP32-S3-LR1121-ePaper-2.13 product photo" width="500"></p>
</div>

---

## ✨ Overview

ESP32-S3 + LR1121 development board with a monochrome e-paper display, battery gauge, RTC, RGB LED and microSD slot. This repository provides ESP-IDF and Arduino examples and hardware resources.

| Feature | Device / interface |
| --- | --- |
| MCU | ESP32-S3-WROOM-1-N16R8 |
| Memory | 16 MB Flash, 8 MB OPI PSRAM |
| Display | 2.13-inch monochrome e-paper, 122 x 250 pixels (250 x 122 landscape), SPI |
| Radio | LR1121, shared SPI |
| Battery gauge / RTC | AXP2602 / PCF85063A, I2C |
| Other | WS2812 RGB LED, 1-bit SDMMC microSD, BOOT and KEY buttons |

## 📦 Quick Start

When example firmware is published, download its package from the
[release page](https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/releases/latest); alternatively, build from source using the setup guides below.

1. Download the `*-combined.zip` package for the example and framework version you need.
2. Extract the archive and install esptool with `python -m pip install esptool`.
3. Connect the board over USB.
4. Run `flash_combined.bat COMx` on Windows or `./flash_combined.sh PORT` on Linux (replace `PORT` with the actual port).
5. Reset the board if it does not restart automatically.

Factory firmware (restores the out-of-box demo): download the file whose name contains `FactoryOnly` and matches your HF or LF board from the [`firmware`](firmware/) folder. Connect the board over USB, erase Flash, then flash the BIN at `0x0` following the [factory flashing and usage instructions](firmware/README.md).

## 🧪 Examples

### ESP-IDF

| Example | Main feature |
| --- | --- |
| [01_ws2812_led](examples/esp-idf/01_ws2812_led/) | RGB LED |
| [02_i2c_scan](examples/esp-idf/02_i2c_scan/) | I2C scan |
| [03_epaper_2_13](examples/esp-idf/03_epaper_2_13/) | E-paper display |
| [04_bat_axp2602](examples/esp-idf/04_bat_axp2602/) | Battery gauge |
| [05_rtc_pcf85063](examples/esp-idf/05_rtc_pcf85063/) | RTC |
| [06_lr1121_pingpong](examples/esp-idf/06_lr1121_pingpong/) | LoRa ping-pong |
| [07_sd_card](examples/esp-idf/07_sd_card/) | microSD card |
| [08_deep_sleep](examples/esp-idf/08_deep_sleep/) | Deep sleep |
| [09_comprehensive_demo](examples/esp-idf/09_comprehensive_demo/) | Comprehensive demo |
| [10_lr1121_lorawan](examples/esp-idf/10_lr1121_lorawan/) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/esp-idf/11_LoRaWAN_ABP/) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/esp-idf/12_LoRaWAN_Class_C/) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/esp-idf/13_LoRaWAN_Multicast/) | LoRaWAN multicast |

### Arduino

| Example | Main feature |
| --- | --- |
| [01_ws2812_led](examples/arduino/examples/01_ws2812_led/) | RGB LED |
| [02_i2c_scan](examples/arduino/examples/02_i2c_scan/) | I2C scan |
| [03_epaper](examples/arduino/examples/03_epaper/) | E-paper display |
| [04_bat_axp2602](examples/arduino/examples/04_bat_axp2602/) | Battery gauge |
| [05_rtc_pcf85063](examples/arduino/examples/05_rtc_pcf85063/) | RTC |
| [06_lr1121_pingpong](examples/arduino/examples/06_lr1121_pingpong/) | LoRa ping-pong |
| [07_sd_card](examples/arduino/examples/07_sd_card/) | microSD card |
| [08_deep_sleep](examples/arduino/examples/08_deep_sleep/) | Deep sleep |
| [09_comprehensive_demo](examples/arduino/examples/09_comprehensive_demo/) | Comprehensive demo |
| [10_lr1121_lorawan](examples/arduino/examples/10_lr1121_lorawan/) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/arduino/examples/11_LoRaWAN_ABP/) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/arduino/examples/12_LoRaWAN_Class_C/) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/arduino/examples/13_LoRaWAN_Multicast/) | LoRaWAN multicast |

Libraries used by the sketches are bundled in [`examples/arduino/libraries`](examples/arduino/libraries/).

## 🛠️ Development Environment

| Framework | Version | Examples |
| --- | --- | ---: |
| ESP-IDF | `v5.5.6`, `v6.1` | 13 |
| Arduino-ESP32 | `3.3.11` | 13 |

See the [ESP-IDF setup](examples/esp-idf/README.md) and [Arduino setup](examples/arduino/README.md).

## 📚 Resources

- [Schematic](hardware/schematic/)
- [Mechanical drawings and 3D model](hardware/mechanical/)
- [Official product search](https://www.waveshare.com/catalogsearch/result/?q=ESP32-S3-LR1121-ePaper-2.13)
- [ESP32 tutorials](https://docs.waveshare.net/ESP32-Tutorials-Intro/)

## 🤝 Support

- Example or repository problem: [open an issue](https://github.com/waveshareteam/esp32-s3-lr1121-epaper-2.13/issues/new/choose).
- Product usage, hardware or order questions: [Waveshare support](https://service.waveshare.com/).

## 📄 License

First-party code: Apache License 2.0, see [LICENSE](LICENSE). Bundled libraries and fonts retain their own licenses.
