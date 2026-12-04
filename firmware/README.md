# Firmware

[English](README.md) | [简体中文](README_ZH.md)

Ready-to-flash firmware tested on the ESP32-S3-LR1121-ePaper-2.13-HF and LF boards. Each file is a merged image flashed at `0x0`; the date in its file name is its version. Older versions are kept; the newest is listed first.

| File | Purpose |
| --- | --- |
| [ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin) | Factory firmware for the HF board, restores the out-of-box demo |
| [ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin) | Factory firmware for the LF board, restores the out-of-box demo |

Download the firmware matching the HF or LF model printed on your board. Connect the board over USB and close any serial monitor using its port.

**Linux Bash / Windows PowerShell:** open a terminal in the folder containing the downloaded BIN and run these commands, replacing `PORT` with the board's serial port. Erasing Flash removes saved settings.

```bash
python -m pip install esptool
python -m esptool --chip esp32s3 --port PORT erase-flash
```

For the **HF** board:

```bash
python -m esptool --chip esp32s3 --port PORT write-flash 0x0 ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin
```

For the **LF** board:

```bash
python -m esptool --chip esp32s3 --port PORT write-flash 0x0 ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin
```

Reset the board after flashing if it does not restart automatically.
