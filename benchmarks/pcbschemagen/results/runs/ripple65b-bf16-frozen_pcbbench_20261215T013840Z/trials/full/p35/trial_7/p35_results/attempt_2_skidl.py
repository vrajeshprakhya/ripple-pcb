from skidl import *

# =========================================================
# Nets
# =========================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")

# Output interface nets
spi     = Net("SPI")
spi_mosi = Net("SPI_MOSI")
spi_miso = Net("SPI_MISO")
spi_nss  = Net("SPI_NSS")
uart    = Net("UART")
uart_rx = Net("UART_RX")
gpio    = Net("GPIO")

# Debug interface nets
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# =========================================================
# Part templates
# =========================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# =========================================================
# MCU
# =========================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power supply connections ----
u1[1]  += vdd3v3    # VBAT
u1[8]  += gnd       # VSSA
u1[9]  += vdd3v3    # VDDA
u1[23] += gnd       # VSS_1
u1[24] += vdd3v3    # VDD_1
u1[35] += gnd       # VSS_2
u1[36] += vdd3v3    # VDD_2
u1[47] += gnd       # VSS_3
u1[48] += vdd3v3    # VDD_3

# ---- Decoupling capacitors (100nF between each VDD and GND) ----
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += gnd   # VDDA
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += gnd   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += gnd   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += gnd   # VDD_3
c5 = C_0805(value="100nF"); c5[1] += u1[1];  c5[2] += gnd   # VBAT

# ---- Reset circuit: 10k pull-up + 100nF RC filter ----
r1 = R_0805(value="10k"); r1[1] += u1[7]; r1[2] += vdd3v3   # NRST pull-up
c6 = C_0805(value="100nF"); c6[1] += u1[7]; c6[2] += gnd   # NRST RC

# ---- BOOT0 pull-down (normal boot from Flash) ----
r2 = R_0805(value="10k"); r2[1] += u1[44]; r2[2] += gnd

# ---- Crystal oscillator load capacitors (HSE pins 5/6) ----
c7 = C_0805(value="100nF"); c7[1] += u1[5]; c7[2] += gnd   # OSC_IN
c8 = C_0805(value="100nF"); c8[1] += u1[6]; c8[2] += gnd   # OSC_OUT

# ---- SWD debug interface ----
u1[34] += swdio     # PA13 / SWDIO
u1[37] += swclk     # PA14 / SWCLK

# ---- UART interface ----
u1[30] += uart      # PA9  / USART1_TX
u1[31] += uart_rx   # PA10 / USART1_RX

# ---- SPI interface ----
u1[15] += spi       # PA5 / SPI1_SCK
u1[16] += spi_miso  # PA6 / SPI1_MISO
u1[17] += spi_mosi  # PA7 / SPI1_MOSI
u1[14] += spi_nss   # PA4 / SPI1_NSS

# ---- GPIO ----
u1[18] += gpio      # PB0

# =========================================================
# Unused pins -> NC
# =========================================================
for pin in [2, 3, 4, 10, 11, 12, 13, 19, 20, 21, 22,
            25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41,
            42, 43, 45, 46]:
    u1[pin] += NC

ERC()
