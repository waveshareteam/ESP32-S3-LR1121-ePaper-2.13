# 05 — PCF85063A RTC

English | [简体中文](README_ZH.md)

## Function

Read the calendar and time from the onboard RTC.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Follow the [Arduino setup](../../README.md), open `05_rtc_pcf85063.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The serial log and e-paper show the RTC time.

## FAQ

The RTC must contain a valid date and time; the example initializes an invalid clock to 2026-01-01 12:00:00.
