from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")

# Output Nets
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
uart_tx = Net("UART_TX")
uart_rx = Net("UART_RX")
swd_dio = Net("SWD_DIO")
swd_clk = Net("SWD_CLK")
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
r_reset[1] += vdd3v3
r_reset[2] += mcu[7] # NRST
c_reset[1] += mcu[7]
c_reset[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Load capacitors for the crystal
c_osc1 = C_0805(value="22pF") # Using 22pF for crystal load
c_osc2 = C_0805(value="22pF")
c_osc1[1] += mcu[5] # OSC_IN
c_osc1[2] += gnd
c_osc2[1] += mcu[6] # OSC_OUT
c_osc2[2] += gnd

# SWD Interface
mcu[34] += swd_dio # PA13
mcu[37] += swd_clk # PA14

# UART Interface
mcu[30] += uart_tx # PA9
mcu[31] += uart_rx # PA10

# SPI Interface
mcu[14] += spi_nss  # PA4
mcu[15] += spi_sck  # PA5
mcu[16] += spi_miso # PA6
mcu[17] += spi_mosi # PA7

# GPIO
mcu[10] += gpio_out # PA0

# Mark unused pins as NC
# Only pins that exist on the part
unused_pins = [2, 3, 4, 11, 12, 13, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

ERC()
