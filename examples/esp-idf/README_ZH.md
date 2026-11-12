# ESP32-S3-LR1121-ePaper-2.13 ESP-IDF 示例

[English](README.md) | 简体中文

## 开发环境

安装产品首页列出的 ESP-IDF 稳定版本，目标为 ESP32-S3，使用 16 MB Flash 和 8 MB OPI PSRAM；版本矩阵见[产品说明](../../README_ZH.md)。

## 板型准备

项目使用 `waveshare/waveshare_boards` 与 `esp_board_manager`，板名为 `esp32_s3_lr1121_epaper_2_13`。板型发布后，在已激活的 ESP-IDF 终端中进入示例目录运行（Linux Bash）：

```bash
python -m pip install esp-bmgr-assist
idf.py bmgr -l
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

当前发布的板卡组件尚未包含本板型；需要先取得配套板型定义，再按组件的开发流程安装到下载组件的 `boards/` 目录，之后执行选板命令。仅运行 `bmgr -l` 不会生成板级代码。

## 示例

| 示例 |
| --- |
| [01_ws2812_led](01_ws2812_led/README_ZH.md) |
| [02_i2c_scan](02_i2c_scan/README_ZH.md) |
| [03_epaper_2_13](03_epaper_2_13/README_ZH.md) |
| [04_bat_axp2602](04_bat_axp2602/README_ZH.md) |
| [05_rtc_pcf85063](05_rtc_pcf85063/README_ZH.md) |
| [06_lr1121_pingpong](06_lr1121_pingpong/README_ZH.md) |
| [07_sd_card](07_sd_card/README_ZH.md) |
| [08_deep_sleep](08_deep_sleep/README_ZH.md) |
| [09_comprehensive_demo](09_comprehensive_demo/README_ZH.md) |
| [10_lr1121_lorawan](10_lr1121_lorawan/README_ZH.md) |
| [11_LoRaWAN_ABP](11_LoRaWAN_ABP/README_ZH.md) |
| [12_LoRaWAN_Class_C](12_LoRaWAN_Class_C/README_ZH.md) |
| [13_LoRaWAN_Multicast](13_LoRaWAN_Multicast/README_ZH.md) |

## 使用说明

LoRaWAN 示例使用占位凭据，按各示例说明建立本地凭据头文件；无线区域须与板卡射频版本、天线和服务器一致。microSD 示例使用 FAT32，综合示例的 Wi-Fi 参数在 `main/app_config.h` 中配置。

电子纸可视分辨率为 122 × 250，横屏为 250 × 122；共享 SPI 上的电子纸刷新会占用无线访问时间。
