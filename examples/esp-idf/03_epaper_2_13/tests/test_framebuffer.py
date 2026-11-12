"""Exercise the actual renderer and SSD16xx setup with a host C compiler."""

from pathlib import Path
import subprocess
import tempfile
import unittest


PROJECT = Path(__file__).resolve().parents[1]


def function(source, name):
    """Extract a function including its declaration and balanced body."""
    marker = source.index(name + "(")
    start = source.rfind("\n", 0, marker) + 1
    body = source.index("{", marker)
    depth = 1
    end = body + 1
    while depth:
        depth += (source[end] == "{") - (source[end] == "}")
        end += 1
    return source[start:end] + "\n"


def run_c(source):
    with tempfile.TemporaryDirectory() as directory:
        src = Path(directory) / "test.c"
        exe = Path(directory) / "test"
        src.write_text(source)
        subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Werror",
                        str(src), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)


class FramebufferTest(unittest.TestCase):
    def test_status_labels_fit_the_visible_screen(self):
        for path in PROJECT.parent.glob("*/components/*_support/src/board_epaper.c"):
            with self.subTest(example=path.parents[3].name):
                source = path.read_text()
                code = ""
                if "static void render_seven_line_grid(" in source:
                    code += function(source, "render_seven_line_grid")
                code += function(source, "board_epaper_show_lines")
                run_c(r'''
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
typedef int esp_err_t;
typedef int epd_update_mode_t;
typedef int lv_text_align_t;
#define ESP_OK 0
#define ESP_ERR_INVALID_ARG 1
#define ESP_ERR_TIMEOUT 2
#define ESP_ERR_INVALID_STATE 3
#define EPD_UPDATE_FULL 0
#define BOARD_EPAPER_MAX_LINES 7U
#define BOARD_EPAPER_FONT NULL
#define LV_OPA_COVER 0
#define LV_OBJ_FLAG_SCROLLABLE 0
#define LV_TEXT_ALIGN_CENTER 0
#define ESP_LOGE(...) ((void)0)
#define ESP_RETURN_ON_FALSE(cond, err, ...) do { if (!(cond)) return err; } while (0)
#define ESP_RETURN_ON_ERROR(call, ...) do { int ret_ = (call); if (ret_) return ret_; } while (0)
typedef struct { int x, y, w, h; } lv_obj_t;
static lv_obj_t screen = {0, 0, 250, 122}, objects[100];
static unsigned used;
static struct { void *display; } s_panel;
int lv_color_black(void) { return 0; }
int lv_color_white(void) { return 1; }
int lv_font_get_line_height(const void *font) { (void)font; return 14; }
int lv_display_get_horizontal_resolution(void *d) { (void)d; return 250; }
int lv_display_get_vertical_resolution(void *d) { (void)d; return 122; }
lv_obj_t *lv_display_get_screen_active(void *d) { (void)d; return &screen; }
void lv_obj_clean(lv_obj_t *o) { (void)o; used = 0; }
void lv_obj_set_style_bg_color(lv_obj_t *o, int c, int s) { (void)o; (void)c; (void)s; }
void lv_obj_set_style_bg_opa(lv_obj_t *o, int c, int s) { (void)o; (void)c; (void)s; }
void lv_obj_set_style_pad_all(lv_obj_t *o, int c, int s) { (void)o; (void)c; (void)s; }
void lv_obj_clear_flag(lv_obj_t *o, int f) { (void)o; (void)f; }
int board_epaper_start(void *out) { (void)out; return ESP_OK; }
bool board_epaper_lock(int wait) { (void)wait; return true; }
void board_epaper_unlock(void) {}
int board_epaper_select_update_mode(bool full) { (void)full; return EPD_UPDATE_FULL; }
int board_epaper_refresh_locked() { return ESP_OK; }
lv_obj_t *panel_rect(lv_obj_t *parent, int x, int y, int w, int h,
                     uint8_t border, int color) {
    (void)border; (void)color;
    assert(x >= 0 && y >= 0 && w > 0 && h > 0);
    assert(x + w <= parent->w && y + h <= parent->h);
    assert(used < 100);
    objects[used] = (lv_obj_t){parent->x + x, parent->y + y, w, h};
    return &objects[used++];
}
lv_obj_t *label_add(lv_obj_t *parent, const char *text, int x, int y, int w,
                    const void *font, int color) {
    (void)text; (void)font;
    return panel_rect(parent, x, y, w, 14, 0, color);
}
void label_set_aligned(lv_obj_t *parent, const char *text, int x, int y, int w,
                       const void *font, int color, int alignment) {
    (void)alignment; (void)label_add(parent, text, x, y, w, font, color);
}
''' + code + r'''
int main(void) {
    const char *lines[7] = {"A", "B", "C", "D", "E", "F", "G"};
    for (unsigned count = 0; count <= 7; ++count)
        assert(board_epaper_show_lines("STATUS", lines, count, false) == ESP_OK);
}
''')

    def test_visible_pixels_and_padding_in_every_example(self):
        for path in PROJECT.parent.glob("*/components/*_support/src/board_epaper.c"):
            with self.subTest(example=path.parents[3].name):
                source = path.read_text()
                code = function(source, "board_epaper_set_bw_pixel")
                code += function(source, "board_epaper_map_lvgl_to_panel")
                run_c(r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <string.h>
static struct { struct { uint16_t width, height; } info; } s_panel = {{122, 250}};
''' + code + r'''
int main(void) {
    /* Guard bytes detect writing outside the 4000-byte controller RAM image. */
    uint8_t guarded[4002];
    memset(guarded, 0xFF, sizeof(guarded));
    uint8_t *fb = guarded + 1;
    uint16_t px, py;
    for (int32_t x = 0; x < 250; ++x) {
        for (int32_t y = 0; y < 122; ++y) {
            assert(board_epaper_map_lvgl_to_panel(x, y, &px, &py));
            board_epaper_set_bw_pixel(fb, px, py, 122, true);
        }
    }
    for (unsigned row = 0; row < 250; ++row) {
        for (unsigned col = 0; col < 15; ++col) assert(fb[row * 16 + col] == 0);
        /* Six invisible pixels in the last byte must stay white. */
        assert(fb[row * 16 + 15] == 0x3F);
    }
    assert(guarded[0] == 0xFF && guarded[4001] == 0xFF);
    assert(!board_epaper_map_lvgl_to_panel(-1, 0, &px, &py));
    assert(!board_epaper_map_lvgl_to_panel(0, -1, &px, &py));
    assert(!board_epaper_map_lvgl_to_panel(250, 0, &px, &py));
    assert(!board_epaper_map_lvgl_to_panel(0, 122, &px, &py));
    assert(board_epaper_map_lvgl_to_panel(0, 121, &px, &py));
    assert(px == 121 && py == 249);
    board_epaper_set_bw_pixel(fb, px, py, 122, false);
    assert(fb[3999] == 0x7F);
}
''')

    def test_buffer_allocation_and_controller_window(self):
        for component in PROJECT.parent.glob("*/components/esp_epaper"):
            with self.subTest(example=component.parents[1].name):
                header = (component / "include/epaper_panel.h").read_text()
                controller = (component / "src/controllers/ssd16xx.c").read_text()
                code = function(header, "epd_calc_buffer_size")
                code += function(controller, "ssd16xx_init")
                code += function(controller, "ssd16xx_update_fast")
                run_c(r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
typedef int esp_err_t;
typedef int epd_spi_t;
typedef struct { uint16_t width, height; } epd_device_t;
#define ESP_OK 0
#define ESP_LOGI(...) ((void)0)
#define RESET(spi) ((void)(spi))
#define WAIT(dev) ((void)(dev))
#define vTaskDelay(ms) ((void)(ms))
#define pdMS_TO_TICKS(ms) (ms)
static unsigned command, offset, x_end, y_end;
static epd_spi_t *epd_get_spi(epd_device_t *dev) { return (int *)dev; }
static uint16_t epd_get_width(epd_device_t *dev) { return dev->width; }
static uint16_t epd_get_height(epd_device_t *dev) { return dev->height; }
#define CMD(spi, cmd) do { (void)(spi); command = (cmd); offset = 0; } while (0)
static void data(unsigned value) {
    if (command == 0x44 && offset == 1) x_end = value;
    if (command == 0x45 && offset == 2) y_end = value;
    if (command == 0x45 && offset == 3) y_end |= value << 8;
    ++offset;
}
#define DATA(spi, value) do { (void)(spi); data(value); } while (0)
''' + code + r'''
int main(void) {
    assert(epd_calc_buffer_size(122, 250, 1) == 4000);
    assert(epd_calc_buffer_size(128, 296, 1) == 4736);
    epd_device_t panel = {122, 250};
    assert(ssd16xx_init(&panel) == ESP_OK);
    assert(x_end == 15 && y_end == 249);
    x_end = y_end = 0;
    assert(ssd16xx_update_fast(&panel) == ESP_OK);
    assert(x_end == 15 && y_end == 249);
}
''')


if __name__ == "__main__":
    unittest.main()
