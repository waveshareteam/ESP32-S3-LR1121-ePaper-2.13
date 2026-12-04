# 固件

[English](README.md) | [简体中文](README_ZH.md)

在 ESP32-S3-LR1121-ePaper-2.13-HF 和 LF 开发板上实测过、可直接烧录的固件。每个文件都是从 `0x0` 烧录的合并镜像，文件名中的日期即版本。旧版本保留在这里，新版本排在前面。

| 文件 | 用途 |
| --- | --- |
| [ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin) | HF 型号出厂固件，恢复开箱演示 |
| [ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin) | LF 型号出厂固件，恢复开箱演示 |

请按开发板上标注的 HF 或 LF 型号下载对应固件，通过 USB 连接开发板，并关闭占用该串口的串口监视器。

## 烧录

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

## 出厂程序使用方法

复位后，RGB 灯依次显示红、绿、蓝，然后保持白灯。屏幕先显示 `SELF TEST`，再显示约 2 秒的 `BOARD TEST` 自检结果，随后进入 `RUNTIME` 运行页。请等运行页出现后再操作按键。

| 按键 | 操作 | 功能 |
| --- | --- | --- |
| KEY（GPIO1） | 单击并松开 | 等待约 600 ms 的双击判定窗口后发送一帧 LoRa 数据，随后恢复接收 |
| KEY（GPIO1） | 双击 | 全屏刷新为纯白 |
| GPIO0 / BOOT | 清醒时单击 | 保持运行 |
| GPIO0 / BOOT | 清醒时双击 | 关闭外设并进入深度休眠 |
| GPIO0 / BOOT | 深度休眠时单击 | 唤醒开发板，重新执行开机自检 |
| RESET | 按下并松开 | 复位开发板，重新执行启动流程 |

双击以两次松开为准，间隔不超过 600 ms。请求休眠后应松开两个按键；唤醒后也需松开 GPIO0 才会继续启动。上电或复位时请保持 GPIO0 松开，以便正常启动。

### LoRa 双板测试

| 固件型号 | 默认频点 |
| --- | --- |
| HF | 868.0 MHz |
| LF | 433.0 MHz |

两种固件均使用 125 kHz 带宽、SF7、CR 4/5、同步字 `0x12`、前导码长度 8、发射功率 22 dBm。请在当地允许的频段和功率范围内使用；默认 HF 与 LF 固件的频点不同。

接好对应频段的天线，准备两块无线参数一致的开发板。等两块均进入运行页后，单击其中一块的 KEY：发送成功时，本机 `T` 计数增加；对端收到数据时，其 `R` 计数增加。再交换方向测试，串口还会显示接收内容、RSSI 和 SNR。程序启动后保持接收，由 KEY 触发发送。

### 屏幕与测试结果

- `T`、`F`、`R` 分别是发送成功、发送失败、接收计数，屏幕以十六进制显示。`AP` 为 Wi-Fi 客户端连接数，`BLE` 为被动扫描计数。默认固件未配置路由器连接，因此 `STA:WAIT` 属于预期状态。
- 运行页默认每 5 分钟刷新，LoRa 收发事件也会触发刷新。KEY 双击刷白后，下次定时刷新或无线收发触发的刷新会恢复运行页；休眠期间电子纸会保留图像。
- 测试 microSD 时，请在开机前插入 FAT 格式的卡。程序只读卡，不格式化或创建测试文件。`N/T` 或 `NOT_TESTED` 表示对应测试未完成，例如 SD 卡未能挂载，具体原因请查看串口日志。`RADIO PASS` 表示初始化通过，验证空口接收还需要另一块开发板。
- RTC 时间无效时会用固件编译时间初始化，已有有效时间则保留；这一初始值不是烧录时的准确时间。
