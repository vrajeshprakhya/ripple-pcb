from skidl import *

# Define Nets
vdd = Net("VDD3V3")
gnd = Net("GND")

# Output Nets
net_spi_nss = Net("SPI_NSS")
net_spi_sck = Net("SPI_SCK")
net_spi_miso = Net("SPI_MISO")
net_spi_mosi = Net("SPI_MOSI")
net_uart_tx = Net("UART_TX")
net_uart_rx = Net("UART_RX")
net_swdio = Net("SWDIO")
net_swclk = Net("SWCLK")
net_gpio = Net("GPIO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[24] += vdd  # VDD_1
mcu[36] += vdd  # VDD_2
mcu[48] += vdd  # VDD_3
mcu[9]  += vdd  # VDDA
mcu[1]  += vdd  # VBAT

mcu[23] += gnd  # VSS_1
mcu[35] += gnd  # VSS_2
mcu[47] += gnd  # VSS_3
mcu[8]  += gnd  # VSSA

# Decoupling Capacitors (100nF for each VDD pin)
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Reset Circuit
r_rst = R_0805(value="10k")
c_rst = C_0805(value="100nF")
r_rst[1] += vdd
r_rst[2] += mcu[7]
c_rst[1] += mcu[7]
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44]
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Note: Crystal is treated as two pins connected to MCU
# Assuming a generic crystal part or simply connecting the pins
# For SKiDL, we simulate the load caps
c_osc1 = C_0805(value="22pF")
c_osc2 = C_0805(value="22pF")
c_osc1[1] += mcu[5] # OSC_IN
c_osc1[2] += gnd
c_osc2[1] += mcu[6] # OSC_OUT
c_osc2[2] += gnd

# SWD Debug Interface
mcu[34] += net_swdio # PA13
mcu[37] += net_swclk # PA14

# UART Interface
mcu[30] += net_uart_tx # PA9
mcu[31] += net_uart_rx # PA10

# SPI Interface
mcu[14] += net_spi_nss  # PA4
mcu[15] += net_spi_sck  # PA5
mcu[16] += net_spi_miso # PA6
mcu[17] += net_spi_mosi # PA7

# GPIO
mcu[10] += net_gpio # PA0

# Mark unused pins as NC
# Pins: 2, 3, 4, 11, 12, 13, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46
unused_pins = [2, 3, 4, 11, 12, 13, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

ERC()
