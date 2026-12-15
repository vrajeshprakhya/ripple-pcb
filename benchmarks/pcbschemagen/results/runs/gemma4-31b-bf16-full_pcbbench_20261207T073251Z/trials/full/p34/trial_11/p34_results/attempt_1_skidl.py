from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_ext = Net("NRST")
tim_out = Net("TIM")
can_h_out = Net("CAN_H")
can_l_out = Net("CAN_L")
spi_net = Net("SPI")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# MCU Power and Decoupling
mcu[24, 36, 48, 9, 1] += vdd3v3
mcu[23, 35, 47, 8] += gnd

# 100nF Decoupling caps for each VDD pin
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_ext
r_rst = R_0805(value="10k")
r_rst[1] += vdd3v3
r_rst[2] += nrst_ext

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44]
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20]
r_boot1[2] += gnd

# SWD Debug Interface
mcu[34] += swdio
mcu[37] += swclk

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode

# CAN Controller <-> Transceiver
mcu[26] += can_trv[1] # MCU CAN_TX -> TRV D
can_trv[4] += mcu[25] # TRV R -> MCU CAN_RX

# CAN Transceiver <-> Bus
can_trv[7] += can_h_out
can_trv[6] += can_l_out

# Transceiver Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Peripheral Outputs
mcu[29] += tim_out # PA8
mcu[15, 16, 17] += spi_net # PA5, PA6, PA7
mcu[10] += gpio_out # PA0

# Unused pins to NC (Example of a few, as per instructions)
# Only marking pins that exist on the part
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 27, 28, 30, 31, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
