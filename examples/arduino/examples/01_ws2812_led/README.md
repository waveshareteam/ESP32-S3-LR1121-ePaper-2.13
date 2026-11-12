# 01 — WS2812 LED

English | [简体中文](README_ZH.md)

## Function

Cycle the onboard RGB LED through red, green, blue and breathing effects.

## Hardware requirements

ESP32-S3-LR1121-ePaper-2.13 and a USB data cable.

## How to run

Follow the [Arduino setup](../../README.md), open `01_ws2812_led.ino`, verify and upload; set Serial Monitor to 115200 baud.

## Expected result

The onboard LED changes color and brightness.

## FAQ

The onboard RGB LED shares the switched peripheral supply; the example enables that supply before driving the LED.
