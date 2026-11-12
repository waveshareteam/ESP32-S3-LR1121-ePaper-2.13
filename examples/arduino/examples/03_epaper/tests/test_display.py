"""Check the real Arduino panel selector and drawing code without an SDK."""

from pathlib import Path
import subprocess
import tempfile
import unittest


LIBRARY = Path(__file__).resolve().parents[2] / "libraries/Waveshare_LR1121_EPaper/src"


class DisplayTest(unittest.TestCase):
    def test_panel_geometry_and_framebuffer_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            (tmp / "Arduino.h").write_text(r'''
#pragma once
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#define PROGMEM
#define INPUT 0
#define OUTPUT 1
#define INPUT_PULLUP 2
#define HIGH 1
#define LOW 0
#define MSBFIRST 1
#define SPI_MODE0 0
inline uint8_t pgm_read_byte(const uint8_t *p) { return *p; }
inline void pinMode(uint8_t, int) {}
inline void digitalWrite(uint8_t, int) {}
inline int digitalRead(uint8_t) { return 0; }
inline void delay(unsigned) {}
inline uint32_t millis() { return 0; }
''')
            (tmp / "SPI.h").write_text(r'''
#pragma once
#include "Arduino.h"
struct SPISettings { SPISettings(unsigned, int, int) {} };
struct Spi {
  void begin(int, int, int) {}
  void beginTransaction(SPISettings) {}
  void endTransaction() {}
  uint8_t transfer(uint8_t value) { return value; }
  void writeBytes(const uint8_t *, size_t) {}
};
inline Spi SPI;
''')
            (tmp / "Wire.h").write_text(r'''
#pragma once
#include "Arduino.h"
struct I2c {
  void begin(int, int, unsigned) {}
  void beginTransmission(uint8_t) {}
  int endTransmission(bool = true) { return 0; }
  void write(uint8_t) {}
  size_t requestFrom(uint8_t, size_t size) { return size; }
  uint8_t read() { return 0; }
};
inline I2c Wire;
''')
            (tmp / "esp32-hal-rgb-led.h").write_text(
                "inline void rgbLedWrite(unsigned, unsigned, unsigned, unsigned) {}\n"
            )
            source = tmp / "test.cpp"
            source.write_text(r'''
#include <cassert>
#include <cstring>
#include "Arduino.h"
#define private public
#include "WaveshareEPaper.h"
#undef private
using namespace waveshare;
int main() {
  const PanelInfo &panel = selectedPanel();
  assert(panel.model == EpaperModel::Epaper213);
  assert(panel.visibleWidth == 122 && panel.ramWidth == 128 && panel.height == 250);
  Epaper display;
  memset(display.buffer_, 0xA5, sizeof(display.buffer_));
  assert(display.begin());
  assert(display.width() == 250 && display.height() == 122);
  assert(display.bufferSize() == 4000);
  for (int x = 0; x < 250; ++x)
    for (int y = 0; y < 122; ++y) display.drawPixel(x, y);
  for (unsigned row = 0; row < 250; ++row) {
    for (unsigned col = 0; col < 15; ++col) assert(display.buffer_[row * 16 + col] == 0);
    assert(display.buffer_[row * 16 + 15] == 0x3F);
  }
  uint8_t before[4000];
  memcpy(before, display.buffer_, sizeof(before));
  display.drawPixel(-1, 0);
  display.drawPixel(0, -1);
  display.drawPixel(250, 0);
  display.drawPixel(0, 122);
  assert(memcmp(before, display.buffer_, sizeof(before)) == 0);
  for (size_t i = 4000; i < sizeof(display.buffer_); ++i) assert(display.buffer_[i] == 0xA5);
  assert(display.refresh(RefreshMode::Full));
}
''')
            executable = tmp / "test"
            subprocess.run([
                "c++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                "-I", str(tmp), "-I", str(LIBRARY), str(source),
                str(LIBRARY / "WaveshareEPaper.cpp"),
                str(LIBRARY / "WaveshareBoard.cpp"), "-o", str(executable),
            ], check=True)
            subprocess.run([str(executable)], check=True)


if __name__ == "__main__":
    unittest.main()
