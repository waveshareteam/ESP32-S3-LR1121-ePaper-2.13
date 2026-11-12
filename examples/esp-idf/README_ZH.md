# ESP32-S3-LR1121-ePaper-2.13 ESP-IDF 示例

[English](README.md) | 简体中文

## 示例

| 示例 | 功能 |
| --- | --- |
| [01_ws2812_led](01_ws2812_led/README_ZH.md) | WS2812 彩灯 |
| [02_i2c_scan](02_i2c_scan/README_ZH.md) | I²C 扫描 |
| [03_epaper_2_13](03_epaper_2_13/README_ZH.md) | 电子纸显示 |
| [04_bat_axp2602](04_bat_axp2602/README_ZH.md) | AXP2602 电量计 |
| [05_rtc_pcf85063](05_rtc_pcf85063/README_ZH.md) | PCF85063A 时钟 |
| [06_lr1121_pingpong](06_lr1121_pingpong/README_ZH.md) | LR1121 点对点通信 |
| [07_sd_card](07_sd_card/README_ZH.md) | microSD 存储卡 |
| [08_deep_sleep](08_deep_sleep/README_ZH.md) | 深度睡眠 |
| [09_comprehensive_demo](09_comprehensive_demo/README_ZH.md) | 综合示例 |
| [10_lr1121_lorawan](10_lr1121_lorawan/README_ZH.md) | LoRaWAN OTAA |
| [11_LoRaWAN_ABP](11_LoRaWAN_ABP/README_ZH.md) | LoRaWAN ABP |
| [12_LoRaWAN_Class_C](12_LoRaWAN_Class_C/README_ZH.md) | LoRaWAN Class C |
| [13_LoRaWAN_Multicast](13_LoRaWAN_Multicast/README_ZH.md) | LoRaWAN 组播 |

<a id="board-manager"></a>

## Board Manager 板型准备

全部示例依赖组件注册表的 `waveshare/waveshare_boards`（版本约束 `"*"`），板型名为 `esp32_s3_lr1121_epaper_2_13`。在已加载 ESP-IDF 的终端中，先进入一个示例目录（Ubuntu Bash）：

```bash
python -m pip install esp-bmgr-assist==0.8.3
idf.py bmgr -l
```

下载组件后，将独立 `waveshare_boards` 仓库中制作好的 `esp32_s3_lr1121_epaper_2_13` 目录复制到该示例的 `managed_components/waveshare__waveshare_boards/boards/`。然后选择板型、编译和烧录：

```bash
idf.py bmgr -b esp32_s3_lr1121_epaper_2_13
idf.py build
idf.py flash monitor
```

每个示例独立下载依赖，需要分别补入板型。删除或重新下载组件后需重新复制；`managed_components/`、`components/gen_bmgr_codes/`、`sdkconfig`、`dependencies.lock` 和 `build/` 均保持在本地。

## 环境与显示

示例沿用参考工程的 ESP-IDF `>=5.5.0,<6.3.0` 约束，可先使用 5.5 稳定版。目标芯片为 ESP32-S3，模组包含 16 MB Flash 和 8 MB OPI PSRAM。

面板可视分辨率为 122×250，横屏为 250×122；控制器每行分配 16 字节，共 4000 字节。普通状态示例采用首帧全刷、最多十次快刷后再全刷，深睡眠示例使用全刷。

## 配置

LoRaWAN 示例需填写各自配置头文件中的网络参数与凭据；综合示例的 Wi-Fi 参数在 `main/app_config.h` 中。SD 示例使用 FAT32 microSD 卡和 1-bit SDMMC。
