# ESP32-C3 Super Mini + 1.54 英寸 ST7789

完整板型 code 为 `esp32-c3-supermini-st7789-240x240`。适用于常见的 ESP32-C3 Super Mini（4 MB Flash、无 PSRAM）和 240×240 SPI ST7789 方屏，不包含音频、摄像头、触摸或蜂窝硬件。

### 接线

断电接线。屏幕由 3V3 供电，GND 共地，不要把 VCC 接到 5 V。表中数字均为 ESP32-C3 的 GPIO 编号。

| ST7789 屏幕引脚 | ESP32-C3 Super Mini |
| --- | --- |
| GND | GND |
| VCC | 3V3 |
| SCL / SCK / CLK | GPIO4 |
| SDA / MOSI / DIN | GPIO6 |
| CS / CE | GPIO7 |
| DC / A0 | GPIO5 |
| RES / RST | GPIO3 |
| BL / BLK / LED | GPIO10，也可直接接 3V3 |
| MISO / SDO | 不接 |

固件使用板载 BOOT 键（GPIO9）作为唯一按键。短按投喂，双击打开照料菜单；菜单内短按选择下一项，双击执行，三击返回。按住约 3 秒后松开会重启设备。烧录或重启时不要一直按住 BOOT，否则芯片会停留在下载模式。

### 构建与烧录

在激活的 ESP-IDF 6.1.1 环境中，于仓库根目录运行：

```sh
python scripts/build_board.py esp32-c3-supermini-st7789-240x240
python scripts/verify.py --board esp32-c3-supermini-st7789-240x240
```

生成的独立固件位于 `dist/esp32-c3-supermini-st7789-240x240/xiaoke-reef-band.bin`。将 `PORT` 换成实际串口后烧录：

```sh
python -m esptool --chip esp32c3 --port PORT write-flash --erase-all 0x0 dist/esp32-c3-supermini-st7789-240x240/xiaoke-reef-band.bin
```

若串口无法自动进入下载模式，可按住 BOOT、短按 RST 后先松开 RST，再松开 BOOT。

不同屏幕模块的方向和色彩可能不同。实机若颜色反相，调整 `board.cpp` 的 `.invert`；若画面镜像或上下颠倒，调整 `.mirror_x`、`.mirror_y` 或 `.swap_xy`；若画面有偏移，调整 `.x_gap` 和 `.y_gap` 后重新构建。
