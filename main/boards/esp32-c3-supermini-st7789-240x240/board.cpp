// SPDX-License-Identifier: MIT
#include "hardware.hpp"

namespace reef_board {
namespace {
const Hardware config{
    .display={
        .host=SPI2_HOST, .create=esp_lcd_new_panel_st7789,
        .sclk=4, .mosi=6, .cs=7, .dc=5, .reset=3, .backlight=10,
        .mode=0, .hz=24000000, .x_gap=0, .y_gap=0,
        .mirror_x=false, .mirror_y=false, .swap_xy=false, .invert=true, .bgr=false, .backlight_active_low=false, .round=false
    },
    .keys={.primary=9, .up=-1, .down=-1, .back=-1, .exit=9, .primary_alias=-1},
};
}
const Hardware& hardware() { return config; }
}
