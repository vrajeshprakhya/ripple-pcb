from skidl import *

# ===================== Nets =====================
vdd      = Net("VDD3V3")
gnd      = Net("GND")

uart_tx  = Net("UART_TX")
uart_rx  = Net("UART_RX")
spi_sck  = Net("SPI_SCK")
spi_mosi = Net("SPI_MOSI")
spi_miso = Net("SPI_MISO")
spi_nss  = Net("SPI_NSS")
gpio_out = Net("GPIO_OUT")
swdio    = Net("SWDIO")
swclk    = Net("SWCLK")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== MCU =====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power rails ----
u1[1]  += vdd   # VBAT
u1[9]  += vdd   # VDDA
u1[24] += vdd   # VDD_1
u1[36] += vdd   # VDD_2
u1[48] += vdd   # VDD_3

u1[8]  += gnd   # VSSA
u1[23] += gnd   # VSS_1
u1[35] += gnd   # VSS_2
u1[47] += gnd   # VSS_3

# ---- Decoupling (100nF per VDD pin) + bulk ----
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += gnd
c5 = C_0805(value="10uF");  c5[1] += vdd;    c5[2] += gnd

# ---- Reset circuit ----
r1 = R_0805(value="10k");   r1[1] += u1[7]; r1[2] += vdd   # NRST pull-up
c6 = C_0805(value="100nF"); c6[1] += u1[7]; c6[2] += gnd   # reset timing cap

# ---- BOOT0 strap (normal boot from Flash) ----
r2 = R_0805(value="10k");   r2[1] += u1[44]; r2[2] += gnd

# ---- SWD debug ----
u1[34] += swdio   # PA13 / SWDIO
u1[37] += swclk   # PA14 / SWCLK

# ---- UART (USART1) ----
u1[30] += uart_tx # PA9  / USART1_TX
u1[31] += uart_rx # PA10 / USART1_RX

# ---- SPI (SPI1) ----
u1[15] += spi_sck  # PA5 / SPI1_SCK
u1[16] += spi_miso # PA6 / SPI1_MISO
u1[17] += spi_mosi # PA7 / SPI1_MOSI
u1[14] += spi_nss  # PA4 / SPI1_NSS

# ---- GPIO ----
u1[2]  += gpio_out # PC13
u1[18] += gpio_out # PB0

# ---- HSE crystal pins (external 8 MHz crystal + 22pF load caps go here) ----
u1[5] += NC   # PD0 / OSC_IN
u1[6] += NC   # PD1 / OSC_OUT

# ---- Unused pins ----
for pin in [3, 4, 10, 11, 12, 13, 19, 20, 21, 22,
            25, 26, 27, 28, 29, 32, 33, 38, 39, 40,
            41, 42, 43, 45, 46]:
    u1[pin] += NC

ERC()
