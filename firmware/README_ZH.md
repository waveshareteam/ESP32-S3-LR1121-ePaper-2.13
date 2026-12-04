# 固件

[English](README.md) | [简体中文](README_ZH.md)

在 ESP32-S3-LR1121-ePaper-2.13-HF 和 LF 开发板上实测过、可直接烧录的固件。每个文件都是从 `0x0` 烧录的合并镜像，文件名中的日期即版本。旧版本保留在这里，新版本排在前面。

| 文件 | 用途 |
| --- | --- |
| [ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin) | HF 型号出厂固件，恢复开箱演示 |
| [ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin) | LF 型号出厂固件，恢复开箱演示 |

请按开发板上标注的 HF 或 LF 型号下载对应固件，通过 USB 连接开发板，并关闭占用该串口的串口监视器。

**Linux Bash / Windows PowerShell：**在下载的 BIN 所在目录打开终端并运行以下命令，将 `PORT` 替换为开发板的实际串口。擦除 Flash 会清除已保存的设置。

```bash
python -m pip install esptool
python -m esptool --chip esp32s3 --port PORT erase-flash
```

**HF** 开发板：

```bash
python -m esptool --chip esp32s3 --port PORT write-flash 0x0 ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin
```

**LF** 开发板：

```bash
python -m esptool --chip esp32s3 --port PORT write-flash 0x0 ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin
```

烧录后如果开发板未自动重启，请手动复位。
