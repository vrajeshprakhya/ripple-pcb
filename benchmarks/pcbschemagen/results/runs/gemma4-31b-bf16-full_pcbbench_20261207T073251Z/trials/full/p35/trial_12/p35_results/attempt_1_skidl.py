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
c_vdd1 = C_0805(value="100nF")
c_vdd1[1] += vdd3v3
c_vdd1[2] += gnd

c_vdd2 = C_0805(value="100nF")
c_vdd2[1] += vdd3v3
c_vdd2[2] += gnd

c_vdd3 = C_0805(value="100nF")
c_vdd3[1] += vdd3v3
c_vdd3[2] += gnd

c_vdda = C_0805(value="100nF")
c_vdda[1] += vdd3v3
c_vdda[2] += gnd

# Reset Circuit
r_rst = R_0805(value="10k")
r_rst[1] += vdd3v3
r_rst[2] += mcu[7]  # NRST

c_rst = C_0805(value="100nF")
c_rst[1] += mcu[7]
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Note: Crystal is treated as a passive component here for simplicity
xtal = Part("test", "Crystal", footprint="test:Crystal") # Assuming a crystal part exists
xtal[1] += mcu[5] # OSC_IN
xtal[2] += mcu[6] # OSC_OUT

c_osc1 = C_0805(value="22pF")
c_osc1[1] += mcu[5]
c_osc1[2] += gnd

c_osc2 = C_0805(value="22pF")
c_osc2[1] += mcu[6]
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
mcu[18] += gpio_out # PB0

# Unused pins
mcu[2] += NC # PC13
mcu[3] += NC # PC14
mcu[4] += NC # PC15
mcu[10] += NC # PA0
mcu[11] += NC # PA1
mcu[12] += NC # PA2
mcu[13] += NC # PA3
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
