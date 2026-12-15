from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_in = Net("NRST")

# Output Nets
tim_net = Net("TIM")
can_h_net = Net("CAN_H")
can_l_net = Net("CAN_L")
spi_net = Net("SPI")
gpio_net = Net("GPIO")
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

mcu[23] += gnd      # VSS_1
mcu[35] += gnd      # VSS_2
mcu[47] += gnd      # VSS_3
mcu[8]  += gnd      # VSSA

# Decoupling Capacitors (100nF for each VDD/VDDA)
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_in
r_rst = R_0805(value="10k")
r_rst[1] += mcu[7]
r_rst[2] += vdd3v3

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2/BOOT1
r_boot1[2] += gnd

# SWD Debug
mcu[34] += swdio # PA13
mcu[37] += swclk # PA14

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3 # VCC
can_trv[2] += gnd     # GND
can_trv[8] += gnd     # RS (High speed)

# MCU <-> Transceiver
mcu[33] += can_trv[1] # PA12 (TX) -> D
can_trv[4] += mcu[32] # R -> PA11 (RX)

# Transceiver <-> Bus
can_trv[7] += can_h_net
can_trv[6] += can_l_net

# Transceiver Decoupling
c_can = C_0805(value="100nF")
c_can[1] += can_trv[3]
c_can[2] += gnd

# Other I/O Assignments
mcu[42] += tim_net   # PB6
mcu[10] += gpio_net  # PA0
mcu[15, 16, 17] += spi_net # PA5, PA6, PA7

# Mark unused pins as NC (Only existing pins)
# Pins not mentioned above are marked NC
used_pins = {1, 24, 36, 48, 9, 23, 35, 47, 8, 7, 44, 20, 34, 37, 33, 32, 42, 10, 15, 16, 17}
all_pins = range(1, 49)
for p in all_pins:
    if p not in used_pins:
        mcu[p] += NC

ERC()
