from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_node = Net("NRST")

# Output Nets
tim_out = Net("TIM")
can_h = Net("CANH")
can_l = Net("CANL")
spi_net = Net("SPI")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[24, 36, 48, 9, 1] += vdd3v3  # VDD_1, VDD_2, VDD_3, VDDA, VBAT
mcu[23, 35, 47, 8] += gnd        # VSS_1, VSS_2, VSS_3, VSSA

# Decoupling Capacitors (100nF for each VDD pin)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd3v3
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd3v3
c_dec2[2] += gnd

c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd3v3
c_dec3[2] += gnd

c_dec_ana = C_0805(value="100nF")
c_dec_ana[1] += vdd3v3
c_dec_ana[2] += gnd

# Reset Circuit
mcu[7] += nrst_node
r_rst = R_0805(value="10k")
r_rst[1] += vdd3v3
r_rst[2] += nrst_node
c_rst = C_0805(value="100nF")
c_rst[1] += nrst_node
c_rst[2] += gnd

# BOOT Configuration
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
can_trv[3] += vdd3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[1] += mcu[33] # TXD from MCU PA12
can_trv[4] += mcu[32] # RXD to MCU PA11
can_trv[7] += can_h
can_trv[6] += can_l

# Transceiver Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd3v3
c_can_dec[2] += gnd

# Peripheral Outputs
mcu[42] += tim_out # PB6
mcu[15, 16, 17] += spi_net # PA5, PA6, PA7
mcu[10] += gpio_out # PA0

# Mark unused pins NC (Subset of pins for brevity, focusing on criticals)
# Only marking pins that exist and are not connected
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 43, 45, 46] += NC

ERC()
