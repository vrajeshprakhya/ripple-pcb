from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")

# Output Nets
uart_tx = Net("UART_TX")
uart_rx = Net("UART_RX")
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[1] += vdd3v3    # VBAT
mcu[9] += vdd3v3    # VDDA
mcu[24] += vdd3v3   # VDD_1
mcu[36] += vdd3v3   # VDD_2
mcu[48] += vdd3v3   # VDD_3

mcu[8] += gnd       # VSSA
mcu[23] += gnd      # VSS_1
mcu[35] += gnd      # VSS_2
mcu[47] += gnd      # VSS_3

# Decoupling Capacitors (100nF for each VDD pin)
for pin in [9, 24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
r_rst = R_0805(value="10k")
c_rst = C_0805(value="100nF")
vdd3v3 += r_rst[1]
r_rst[2] += mcu[7]
mcu[7] += c_rst[1]
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
mcu[44] += r_boot0[1]
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Assuming a crystal is represented by a part or simply connecting pins
# In SKiDL for this task, we treat the crystal as a component
crystal = Part("test", "Crystal", footprint="test:Crystal") # Hypothetical crystal part
mcu[5] += crystal[1]
mcu[6] += crystal[2]
c_xtal1 = C_0805(value="22pF")
c_xtal2 = C_0805(value="22pF")
mcu[5] += c_xtal1[1]
c_xtal1[2] += gnd
mcu[6] += c_xtal2[1]
c_xtal2[2] += gnd

# SWD Interface
mcu[34] += swdio
mcu[37] += swclk

# UART
mcu[30] += uart_tx
mcu[31] += uart_rx

# SPI
mcu[14] += spi_nss
mcu[15] += spi_sck
mcu[16] += spi_miso
mcu[17] += spi_mosi

# GPIO
mcu[10] += gpio_out

# Mark unused pins as NC
# Pins: 1, 5, 6, 7, 8, 9, 10, 14, 15, 16, 17, 23, 24, 30, 31, 34, 35, 36, 37, 44, 47, 48 are used
used_pins = {1, 5, 6, 7, 8, 9, 10, 14, 15, 16, 17, 23, 24, 30, 31, 34, 35, 36, 37, 44, 47, 48}
all_pins = range(1, 49)
for p in all_pins:
    if p not in used_pins:
        mcu[p] += NC

ERC()
