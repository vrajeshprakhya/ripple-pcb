from skidl import *

# Define nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")

# Output nets
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
uart_tx = Net("UART_TX")
uart_rx = Net("UART_RX")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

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
    cap[1] += mcu[pin]
    cap[2] += gnd

# Reset Circuit
r_rst = R_0805(value="10k")
c_rst = C_0805(value="100nF")
vdd3v3 += r_rst[1]
r_rst[2] += mcu[7]  # NRST
mcu[7] += c_rst[1]
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
mcu[44] += r_boot0[1] # BOOT0
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Assuming a crystal is represented by a part or just the caps for this schematic
# Since no 'Crystal' part is provided, we connect the pins and the load caps
c_osc1 = C_0805(value="22pF")
c_osc2 = C_0805(value="22pF")
mcu[5] += c_osc1[1] # OSC_IN
c_osc1[2] += gnd
mcu[6] += c_osc2[1] # OSC_OUT
c_osc2[2] += gnd

# SWD Interface
mcu[34] += swdio # PA13
mcu[37] += swclk # PA14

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

# Unused pins
mcu[2] += NC # PC13
mcu[3] += NC # PC14
mcu[4] += NC # PC15
mcu[11] += NC # PA1
mcu[12] += NC # PA2
mcu[13] += NC # PA3
mcu[18] += NC # PB0
mcu[19] += NC # PB1
mcu[20] += NC # PB2
mcu[21] += NC # PB10
mcu[22] += NC # PB11
mcu[25] += NC # PB12
mcu[26] += NC # PB13
mcu[27] += NC # PB14
mcu[28] += NC # PB15
mcu[29] += NC # PA8
mcu[32] += NC # PA11
mcu[33] += NC # PA12
mcu[38] += NC # PA15
mcu[39] += NC # PB3
mcu[40] += NC # PB4
mcu[41] += NC # PB5
mcu[42] += NC # PB6
mcu[43] += NC # PB7
mcu[45] += NC # PB8
mcu[46] += NC # PB9

ERC()
