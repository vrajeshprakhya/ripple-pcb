from skidl import *

# Define Nets
vdd = Net("VDD3V3")
gnd = Net("GND")
nrst_ext = Net("NRST")

# Output Nets
tim_out = Net("TIM")
can_h_out = Net("CAN_H")
can_l_out = Net("CAN_L")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_out = Net("GPIO")

# Debug Nets
swdio = Net("SWDIO")
swclk = Net("SWCLK")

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
mcu[23] += gnd  # VSS_1
mcu[35] += gnd  # VSS_2
mcu[47] += gnd  # VSS_3
mcu[8]  += gnd  # VSSA
mcu[1]  += vdd  # VBAT

# Decoupling Caps for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_ext
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += nrst_ext

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44]
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20]
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio
mcu[37] += swclk

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[1] += mcu[33] # TXD from MCU PA12
can_trv[4] += mcu[32] # RXD to MCU PA11
can_trv[7] += can_h_out
can_trv[6] += can_l_out

# Decoupling for CAN Transceiver
c_can = C_0805(value="100nF")
c_can[1] += vdd
c_can[2] += gnd

# Peripheral Routing
mcu[42] += tim_out    # PB6
mcu[15] += spi_sck     # PA5
mcu[16] += spi_miso    # PA6
mcu[17] += spi_mosi    # PA7
mcu[10] += gpio_out    # PA0

# Unused Pins
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 43, 45, 46] += NC
can_trv[5] += NC # VREF

ERC()
