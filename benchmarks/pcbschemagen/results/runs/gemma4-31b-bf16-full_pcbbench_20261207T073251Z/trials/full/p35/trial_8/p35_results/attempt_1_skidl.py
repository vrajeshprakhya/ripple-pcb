from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")

# Output Nets
swdio = Net("SWDIO")
swclk = Net("SWCLK")
uart_tx = Net("UART_TX")
uart_rx = Net("UART_RX")
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_out = Net("GPIO")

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
r_reset = R_0805(value="10k")
c_reset = C_0805(value="100nF")
mcu[7] += r_reset[1]
r_reset[2] += vdd3v3
mcu[7] += c_reset[1]
c_reset[2] += gnd

# Boot Configuration (Boot from Flash)
r_boot0 = R_0805(value="10k")
mcu[44] += r_boot0[1]
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Assuming crystal is a 2-pin component for simplicity in this library context
# Using two R/C style parts to simulate crystal and load caps
xtal = Part("test", "Crystal", footprint="test:Crystal") # Generic crystal
mcu[5] += xtal[1]
mcu[6] += xtal[2]
c_load1 = C_0805(value="22pF")
c_load1[1] += mcu[5]
c_load1[2] += gnd
c_load2 = C_0805(value="22pF")
c_load2[1] += mcu[6]
c_load2[2] += gnd

# SWD Interface
mcu[34] += swdio
mcu[37] += swclk

# UART Interface
mcu[30] += uart_tx
mcu[31] += uart_rx

# SPI Interface
mcu[14] += spi_nss
mcu[15] += spi_sck
mcu[16] += spi_miso
mcu[17] += spi_mosi

# GPIO
mcu[18] += gpio_out

# Mark unused pins as NC
# Pins: 2, 3, 4, 10, 11, 12, 13, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46
unused_pins = [2, 3, 4, 10, 11, 12, 13, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

ERC()
