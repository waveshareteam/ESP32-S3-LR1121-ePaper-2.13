#pragma once

#include <stdint.h>
#include "app_config.h"

struct DebouncedButton {
  bool raw = false, stable = false, armed = false;
  uint32_t changed = 0;
  bool poll(bool down, uint32_t now) {
    if (down != raw) { raw = down; changed = now; }
    if (now - changed < TEST_BUTTON_DEBOUNCE_MS) return false;
    if (!raw) armed = true;
    if (raw == stable) return false;
    stable = raw;
    return stable && armed;
  }
};

struct SleepGesture {
  bool pending = false;
  uint32_t firstAt = 0;
  bool update(bool pressed, uint32_t now) {
    if (pending && now - firstAt > TEST_GPIO0_DOUBLE_CLICK_MS) pending = false;
    if (!pressed) return false;
    if (pending) { pending = false; return true; }
    pending = true;
    firstAt = now;
    return false;
  }
};

enum class KeyAction { None, Single, Double };

struct KeyGesture {
  DebouncedButton button;
  bool pending = false, pressSeen = false;
  uint32_t firstRelease = 0;

  KeyAction update(bool down, uint32_t now) {
    KeyAction action = KeyAction::None;
    if (pending && now - firstRelease > TEST_GPIO1_DOUBLE_CLICK_MS) {
      pending = false;
      action = KeyAction::Single;
    }
    const bool wasDown = button.stable;
    if (button.poll(down, now)) pressSeen = true;
    if (wasDown && !button.stable && pressSeen) {
      pressSeen = false;
      if (pending) {
        pending = false;
        return KeyAction::Double;
      }
      pending = true;
      firstRelease = now;
    }
    return action;
  }
};
