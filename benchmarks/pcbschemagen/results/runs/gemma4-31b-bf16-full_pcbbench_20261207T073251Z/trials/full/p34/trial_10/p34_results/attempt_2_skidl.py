from skidl import *

# Define Nets
vdd = Net("VDD3V3")
gnd = Net("GND")
nrst_in = Net("NRST")

# Output Nets
tim_net = Net("TIM")
can_net_h = Net("CAN_H")
can_net_l = Net("CAN_L")
spi_net = Net("SPI")
gpio_net = Net("GPIO")
swdio_net = Net("SWDIO")
swclk_net = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[1] += vdd    # VBAT
mcu[9] += vdd    # VDDA
mcu[24] += vdd   # VDD_1
mcu[36] += vdd   # VDD_2
mcu[48] += vdd   # VDD_3

mcu[8] += gnd    # VSSA
mcu[23] += gnd   # VSS_1
mcu[35] += gnd   # VSS_2
mcu[47] += gnd   # VSS_3

# Decoupling Capacitors for MCU
for pin in [1, 9, 24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_in
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += nrst_in

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2 (BOOT1)
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio_net # PA13
mcu[37] += swclk_net # PA14

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd    # VCC
can_trv[2] += gnd    # GND
can_trv[8] += gnd    # RS (High speed)
can_trv[5] += NC     # VREF (Output pin, not used)

# CAN MCU Connections
mcu[33] += can_trv[1] # PA12 (TX) -> D
mcu[32] += can_trv[4] # PA11 (RX) <- R

# CAN Bus Outputs
can_trv[7] += can_net_h
can_trv[6] += can_net_l

# CAN Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd
c_can[2] += gnd

# Other Peripheral Mappings
mcu[29] += tim_net   # PA8 -> TIM
mcu[15] += spi_net   # PA5 (SCK) -> SPI
mcu[16] += spi_net   # PA6 (MISO) -> SPI
mcu[17] += spi_net   # PA7 (MOSI) -> SPI
mcu[18] += gpio_net  # PB0 -> GPIO

# Mark all remaining unused pins as NC to satisfy ERC
unused_mcu_pins = [
    2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 19, 21, 22, 
    25, 26, 27, 28, 30, 31, 38, 39, 40, 41, 42, 43, 45, 46
]
for pin in unused_mcu_pins:
    mcu[pin] += NC

ERC()
