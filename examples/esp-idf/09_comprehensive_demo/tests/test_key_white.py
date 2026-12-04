"""Run actual KEY filter/task and white-screen API against host mocks."""
from pathlib import Path
import unittest

from test_runtime_resources import run_c, section

PROJECT = Path(__file__).resolve().parents[1]


class KeyWhiteTest(unittest.TestCase):
    def test_key_timing_and_exclusive_actions(self):
        path = PROJECT / 'main/app_buttons.c'
        types = section(path, 'typedef struct {', 'static QueueHandle_t')
        functions = section(path, 'static bool filter_sample', 'static void remove_isr_handlers')
        run_c(r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdatomic.h>
#include <stddef.h>
typedef uint32_t TickType_t;
typedef int gpio_num_t;
#define BOARD_BUTTON_SLEEP_GPIO 0
#define BOARD_BUTTON_RADIO_GPIO 1
#define BUTTON_SAMPLE_MS 10
#define TEST_BUTTON_DEBOUNCE_MS 40
#define TEST_GPIO0_DOUBLE_CLICK_MS 600
#define TEST_GPIO1_DOUBLE_CLICK_MS 600
#define APP_EVENT_BUTTON_GPIO0 1
#define APP_EVENT_BUTTON_GPIO1 2
#define APP_EVENT_BUTTON_GPIO1_DOUBLE 3
#define pdTRUE 1
#define pdMS_TO_TICKS(ms) (ms)
#define BUTTON_TASK_DONE 1
#define ESP_LOGI(...) ((void)0)
static atomic_bool s_stop;
static int s_done;
static uint32_t elapsed, origin, duration;
static unsigned events[8], count;
static uint32_t event_time[8];
static unsigned intervals[8][2], interval_count;
static TickType_t xTaskGetTickCount(void) { return origin + elapsed; }
static int gpio_get_level(gpio_num_t gpio) {
    if (gpio == 0) return 1;
    for (unsigned i = 0; i < interval_count; ++i)
        if (elapsed >= intervals[i][0] && elapsed < intervals[i][1]) return 0;
    return 1;
}
static int ulTaskNotifyTake(int clear, int wait) {
    (void)clear; elapsed += wait;
    if (elapsed >= duration) atomic_store(&s_stop, true);
    return 0;
}
static void post_button_event(int type) {
    assert(count < 8); event_time[count] = elapsed; events[count++] = type;
}
static void xEventGroupSetBits(int group, int bits) { (void)group; (void)bits; }
static void vTaskDelete(void *task) { (void)task; }
''' + types + functions + r'''
static void reset(unsigned n, unsigned end) {
    count = elapsed = origin = 0; interval_count = n; duration = end;
    atomic_store(&s_stop, false);
}
static void press(unsigned i, unsigned start, unsigned end) {
    intervals[i][0] = start; intervals[i][1] = end;
}
int main(void) {
    /* Single click waits for the double-click window; emits one TX only. */
    reset(1, 1000); press(0, 50, 150); button_task(NULL);
    assert(count == 1 && events[0] == 2 && event_time[0] == 800);
    /* Double click must never emit a TX, even before the second click. */
    reset(2, 1200); press(0, 50, 150); press(1, 250, 350); button_task(NULL);
    assert(count == 1 && events[0] == 3 && event_time[0] == 390);
    /* Boundary: exactly 600 ms between debounced releases is a double click. */
    reset(2, 1500); press(0, 50, 150); press(1, 650, 750); button_task(NULL);
    assert(count == 1 && events[0] == 3);
    /* Outside the window, two singles are retained. */
    reset(2, 1800); press(0, 50, 150); press(1, 800, 900); button_task(NULL);
    assert(count == 2 && events[0] == 2 && events[1] == 2);
    /* Long hold emits once after release, never repeats while held. */
    reset(1, 1800); press(0, 50, 1000); button_task(NULL);
    assert(count == 1 && events[0] == 2 && event_time[0] == 1650);
    /* Contact bounce shorter than debounce produces no action. */
    reset(3, 1000); press(0, 50, 60); press(1, 70, 80); press(2, 90, 100);
    button_task(NULL); assert(count == 0);
    /* A key held at service start must not become a phantom click. */
    reset(1, 1000); press(0, 0, 100); button_task(NULL); assert(count == 0);
    /* Shutdown discards the pending single click. */
    reset(1, 500); press(0, 50, 150); button_task(NULL); assert(count == 0);
    /* Tick wrap must preserve the double-click interval. */
    reset(2, 1200); origin = UINT32_MAX - 200;
    press(0, 50, 150); press(1, 250, 350); button_task(NULL);
    assert(count == 1 && events[0] == 3);
    return 0;
}
''')

    def test_clear_renders_white_with_full_refresh_and_unlocks(self):
        path = PROJECT / 'components/esp32_s3_lr1121_epaper_2_13_support/src/board_epaper.c'
        code = section(path, 'esp_err_t board_epaper_clear_white(void)', '#define BOARD_EPAPER_FONT')
        run_c(r'''
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
typedef int esp_err_t;
typedef struct { int children, color, opacity, border; } lv_obj_t;
static lv_obj_t screen;
static struct { void *display; void *epd; } s_panel = { &screen, &screen };
static bool s_started = true, s_sleeping, locked, deny_lock, no_screen;
static unsigned refreshes;
static int refresh_result;
#define ESP_OK 0
#define ESP_ERR_INVALID_STATE 1
#define ESP_ERR_TIMEOUT 2
#define EPD_UPDATE_FULL 4
#define LV_OPA_COVER 255
#define ESP_RETURN_ON_FALSE(a, err, ...) do { if (!(a)) return err; } while (0)
static bool board_epaper_lock(int timeout) {
    (void)timeout; assert(!locked); return locked = !deny_lock;
}
static void board_epaper_unlock(void) { assert(locked); locked = false; }
static lv_obj_t *lv_display_get_screen_active(void *display) {
    (void)display; return no_screen ? NULL : &screen;
}
static void lv_obj_clean(lv_obj_t *obj) { assert(locked); obj->children = 0; }
static int lv_color_white(void) { return 255; }
static void lv_obj_set_style_bg_color(lv_obj_t *obj, int value, int sel) {
    (void)sel; obj->color = value;
}
static void lv_obj_set_style_bg_opa(lv_obj_t *obj, int value, int sel) {
    (void)sel; obj->opacity = value;
}
static void lv_obj_set_style_border_width(lv_obj_t *obj, int value, int sel) {
    (void)sel; obj->border = value;
}
static esp_err_t board_epaper_refresh_locked(int mode) {
    assert(locked && mode == EPD_UPDATE_FULL);
    assert(!screen.children && screen.color == 255 && screen.opacity == 255 && !screen.border);
    ++refreshes; return refresh_result;
}
''' + code + r'''
int main(void) {
    screen.children = 20; screen.border = 1;
    assert(board_epaper_clear_white() == ESP_OK && refreshes == 1 && !locked);
    refresh_result = 7;
    assert(board_epaper_clear_white() == 7 && refreshes == 2 && !locked);
    s_sleeping = true;
    assert(board_epaper_clear_white() == ESP_ERR_INVALID_STATE && refreshes == 2 && !locked);
    s_sleeping = false; no_screen = true;
    assert(board_epaper_clear_white() == ESP_ERR_INVALID_STATE && !locked);
    deny_lock = true;
    assert(board_epaper_clear_white() == ESP_ERR_TIMEOUT && !locked);
    return 0;
}
''')


if __name__ == '__main__':
    unittest.main()
