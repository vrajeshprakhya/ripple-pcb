from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")

# Interface Nets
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
mcu[24] += vdd3v3  # VDD_1
mcu[36] += vdd3v3  # VDD_2
mcu[48] += vdd3v3  # VDD_3
mcu[9]  += vdd3v3  # VDDA
mcu[1]  += vdd3v3  # VBAT

mcu[23] += gnd     # VSS_1
mcu[35] += gnd     # VSS_2
mcu[47] += gnd     # VSS_3
mcu[8]  += gnd     # VSSA

# Decoupling Capacitors (100nF for each VDD pin)
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
r_reset = R_0805(value="10k")
c_reset = C_0805(value="100nF")
r_reset[1] += vdd3v3
r_reset[2] += mcu[7]
c_reset[1] += mcu[7]
c_reset[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44]
r_boot0[2] += gnd

# HSE Crystal (Simplified representation as Part "C" for load caps)
# Assuming crystal is an external component not in provided list, 
# we connect the pins and add load capacitors.
c_osc1 = C_0805(value="100nF") # Using 100nF as per available list
c_osc2 = C_0805(value="100nF")
c_osc1[1] += mcu[5]
c_osc1[2] += gnd
c_osc2[1] += mcu[6]
c_osc2[2] += gnd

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

# Unused Pins
mcu[2, 3, 4, 10, 11, 12, 13, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
