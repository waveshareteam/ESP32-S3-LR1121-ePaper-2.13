# Firmware

[English](README.md) | [简体中文](README_ZH.md)

Ready-to-flash firmware tested on the ESP32-S3-LR1121-ePaper-2.13-HF and LF boards. Each file is a merged image flashed at `0x0`; the date in its file name is its version. Older versions are kept; the newest is listed first.

| File | Purpose |
| --- | --- |
| [ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-HF_FactoryOnly_20261112.bin) | Factory firmware for the HF board, restores the out-of-box demo |
| [ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin](ESP32-S3-LR1121-ePaper-2.13-LF_FactoryOnly_20261112.bin) | Factory firmware for the LF board, restores the out-of-box demo |

Download the firmware matching the HF or LF model printed on your board. Connect the board over USB and close any serial monitor using its port.

## Flashing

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

## Using the factory demo

After reset, the RGB LED cycles through red, green and blue, then stays white. The display shows `SELF TEST`, followed by the `BOARD TEST` results for about two seconds, then the `RUNTIME` page. Wait for the runtime page before using the buttons.

| Button | Action | Result |
| --- | --- | --- |
| KEY (GPIO1) | Single click and release | Sends one LoRa packet after the approximately 600 ms double-click window, then resumes reception |
| KEY (GPIO1) | Double click | Refreshes the entire screen to white |
| GPIO0 / BOOT | Single click while awake | Keeps the board running |
| GPIO0 / BOOT | Double click while awake | Shuts down peripherals and enters deep sleep |
| GPIO0 / BOOT | Single click during deep sleep | Wakes the board and runs the startup self-test again |
| RESET | Press and release | Resets the board and runs the startup sequence again |

For a double click, the interval between the two releases must be no more than 600 ms. Release both buttons after requesting sleep; wakeup also requires releasing GPIO0 before startup continues. Keep GPIO0 released during power-on or reset to allow normal boot.

### LoRa link test

| Firmware variant | Default frequency |
| --- | --- |
| HF | 868.0 MHz |
| LF | 433.0 MHz |

Both variants use 125 kHz bandwidth, SF7, CR 4/5, sync word `0x12`, preamble length 8 and 22 dBm transmit power. Use a profile permitted in your region; the default HF and LF profiles use different frequencies.

Connect suitable antennas and use two boards with matching radio parameters. Once both show the runtime page, single-click KEY on one board: its `T` counter increases on successful transmission, and the receiving board's `R` counter increases when it receives the packet. Repeat in the other direction; a serial monitor also shows the received payload, RSSI and SNR. The firmware starts in receive mode, with transmission triggered by KEY.

### Display and test results

- `T`, `F` and `R` are successful transmissions, failed transmissions and received packets; the screen displays these counters in hexadecimal. `AP` shows the number of Wi-Fi clients and `BLE` shows the passive scan count. The default firmware has no configured router connection, so `STA:WAIT` is expected.
- The runtime screen refreshes every five minutes and after LoRa transmit/receive events. After KEY double-click clears the screen, the next scheduled or radio-triggered refresh restores the runtime page. The e-paper retains its image during sleep.
- To test microSD, insert a FAT-formatted card before startup. The test reads the card without formatting it or creating test files. `N/T` or `NOT_TESTED` means that a test was not completed, for example because the SD card could not be mounted; check the serial log for the reason. `RADIO PASS` confirms initialization; a second board is needed to verify reception over the air.
- If the RTC time is invalid, the test initializes it from the firmware's compile time and preserves an existing valid time. This initial value is not the current time at flashing.
