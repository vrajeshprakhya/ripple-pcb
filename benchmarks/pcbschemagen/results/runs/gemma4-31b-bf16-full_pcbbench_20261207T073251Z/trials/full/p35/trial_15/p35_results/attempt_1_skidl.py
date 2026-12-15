from skidl import *

# Define Nets
vdd = Net("VDD3V3")
gnd = Net("GND")
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
uart_tx = Net("UART_TX")
uart_rx = Net("UART_RX")
swdio = Net("SWDIO")
swclk = Net("SWCLK")
gpio_out = Net("GPIO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[1] += vdd        # VBAT
mcu[9] += vdd        # VDDA
mcu[24] += vdd       # VDD_1
mcu[36] += vdd       # VDD_2
mcu[48] += vdd       # VDD_3

mcu[8] += gnd        # VSSA
mcu[23] += gnd       # VSS_1
mcu[35] += gnd       # VSS_2
mcu[47] += gnd       # VSS_3

# Decoupling Capacitors (100nF for every VDD pin)
cvdd1 = C_0805(value="100nF")
cvdd1[1] += vdd
cvdd1[2] += gnd

cvdd2 = C_0805(value="100nF")
cvdd2[1] += vdd
cvdd2[2] += gnd

cvdd3 = C_0805(value="100nF")
cvdd3[1] += vdd
cvdd3[2] += gnd

cvdda = C_0805(value="100nF")
cvdda[1] += vdd
cvdda[2] += gnd

# Reset Circuit
r_rst = R_0805(value="10k")
c_rst = C_0805(value="100nF")
vdd += r_rst[1]
r_rst[2] += mcu[7]   # NRST
mcu[7] += c_rst[1]
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
mcu[44] += r_boot0[1] # BOOT0
r_boot0[2] += gnd

# Crystal Oscillator (HSE)
# Note: Using 100nF as it's the closest allowed value from the provided list
cx1 = C_0805(value="100nF")
cx2 = C_0805(value="100nF")
mcu[5] += cx1[1]      # OSC_IN
cx1[2] += gnd
mcu[6] += cx2[1]      # OSC_OUT
cx2[2] += gnd

# UART Interface
mcu[30] += uart_tx    # PA9
mcu[31] += uart_rx    # PA10

# SPI Interface
mcu[14] += spi_nss    # PA4
mcu[15] += spi_sck    # PA5
mcu[16] += spi_miso   # PA6
mcu[17] += spi_mosi   # PA7

# SWD Debug Interface
mcu[34] += swdio       # PA13
mcu[37] += swclk      # PA14

# GPIO
mcu[10] += gpio_out   # PA0

# Mark unused pins as NC
mcu[2] += NC   # PC13
mcu[3] += NC   # PC14
mcu[4] += NC   # PC15
mcu[11] += NC  # PA1
mcu[12] += NC  # PA2
mcu[13] += NC  # PA3
mcu[18] += NC  # PB0
mcu[19] += NC  # PB1
mcu[20] += NC  # PB2
mcu[21] += NC  # PB10
mcu[22] += NC  # PB11
mcu[25] += NC  # PB12
mcu[26] += NC  # PB13
mcu[27] += NC  # PB14
mcu[28] += NC  # PB15
mcu[29] += NC  # PA8
mcu[32] += NC  # PA11
mcu[33] += NC  # PA12
mcu[38] += NC  # PA15
mcu[39] += NC  # PB3
mcu[40] += NC  # PB4
mcu[41] += NC  # PB5
mcu[42] += NC  # PB6
mcu[43] += NC  # PB7
mcu[45] += NC  # PB8
mcu[46] += NC  # PB9

ERC()
