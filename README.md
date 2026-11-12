# ESP32-S3-LR1121-ePaper-2.13

English | [简体中文](README_ZH.md)

ESP32-S3 + LR1121 development board with a 2.13-inch monochrome e-paper display, AXP2602 battery gauge, PCF85063A RTC, WS2812 and microSD slot.

## Hardware

| Hardware | Configuration |
| --- | --- |
| Module | ESP32-S3-WROOM-1-N16R8, 16 MB Flash / 8 MB OPI PSRAM |
| E-paper | 122 x 250, landscape 250 x 122, 1-bit monochrome |
| Shared SPI | SCK=40, MOSI=45, MISO=46 |
| Display control | BUSY=8, RST=9, DC=17, CS=18, active-high power enable=38 |
| LR1121 | DIO1=6, RST=39, BUSY=41, NSS=42; DIO7/8 not connected to MCU |
| I2C | SDA=13, SCL=14; RTC=0x51, AXP2602=0x62 |
| Other | RTC INT=7, WS2812=21, SD CMD/D0/CLK=10/11/12, BOOT/KEY=0/1 |

## Examples

### ESP-IDF

[Setup and run instructions](examples/esp-idf/README.md)

| Example | Function |
| --- | --- |
| [01_ws2812_led](examples/esp-idf/01_ws2812_led/README.md) | WS2812 LED |
| [02_i2c_scan](examples/esp-idf/02_i2c_scan/README.md) | I2C scan |
| [03_epaper_2_13](examples/esp-idf/03_epaper_2_13/README.md) | E-paper display |
| [04_bat_axp2602](examples/esp-idf/04_bat_axp2602/README.md) | AXP2602 battery gauge |
| [05_rtc_pcf85063](examples/esp-idf/05_rtc_pcf85063/README.md) | PCF85063A RTC |
| [06_lr1121_pingpong](examples/esp-idf/06_lr1121_pingpong/README.md) | LR1121 ping-pong |
| [07_sd_card](examples/esp-idf/07_sd_card/README.md) | microSD card |
| [08_deep_sleep](examples/esp-idf/08_deep_sleep/README.md) | Deep sleep |
| [09_comprehensive_demo](examples/esp-idf/09_comprehensive_demo/README.md) | Comprehensive demo |
| [10_lr1121_lorawan](examples/esp-idf/10_lr1121_lorawan/README.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/esp-idf/11_LoRaWAN_ABP/README.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/esp-idf/12_LoRaWAN_Class_C/README.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/esp-idf/13_LoRaWAN_Multicast/README.md) | LoRaWAN multicast |
### Arduino

[Setup and run instructions](examples/arduino/README.md)

| Example | Function |
| --- | --- |
| [01_ws2812_led](examples/arduino/01_ws2812_led/README.md) | WS2812 LED |
| [02_i2c_scan](examples/arduino/02_i2c_scan/README.md) | I2C scan |
| [03_epaper](examples/arduino/03_epaper/README.md) | E-paper display |
| [04_bat_axp2602](examples/arduino/04_bat_axp2602/README.md) | AXP2602 battery gauge |
| [05_rtc_pcf85063](examples/arduino/05_rtc_pcf85063/README.md) | PCF85063A RTC |
| [06_lr1121_pingpong](examples/arduino/06_lr1121_pingpong/README.md) | LR1121 ping-pong |
| [07_sd_card](examples/arduino/07_sd_card/README.md) | microSD card |
| [08_deep_sleep](examples/arduino/08_deep_sleep/README.md) | Deep sleep |
| [09_comprehensive_demo](examples/arduino/09_comprehensive_demo/README.md) | Comprehensive demo |
| [10_lr1121_lorawan](examples/arduino/10_lr1121_lorawan/README.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](examples/arduino/11_LoRaWAN_ABP/README.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](examples/arduino/12_LoRaWAN_Class_C/README.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](examples/arduino/13_LoRaWAN_Multicast/README.md) | LoRaWAN multicast |

## Resources

- [Schematic](hardware/schematics/ESP32-S3-LR1121-ePaper-2.13-Schematics.pdf)
- [Mechanical drawing](hardware/mechanical/ESP32-S3-LR1121-ePaper-2.13-外形尺寸图-20261016.pdf)
