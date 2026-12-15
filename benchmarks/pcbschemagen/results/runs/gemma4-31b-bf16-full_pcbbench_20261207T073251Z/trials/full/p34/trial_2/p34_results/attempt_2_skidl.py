from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_node = Net("NRST")

# Output Nets
net_tim = Net("TIM")
net_can_h = Net("CAN_H")
net_can_l = Net("CAN_L")
net_spi_nss = Net("SPI_NSS")
net_spi_sck = Net("SPI_SCK")
net_spi_miso = Net("SPI_MISO")
net_spi_mosi = Net("SPI_MOSI")
net_gpio = Net("GPIO")
net_swdio = Net("SWDIO")
net_swclk = Net("SWCLK")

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
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_node
r_rst_pull = R_0805(value="10k")
r_rst_pull[1] += vdd3v3
r_rst_pull[2] += nrst_node

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2 (BOOT1)
r_boot1[2] += gnd

# SWD Interface
mcu[34] += net_swdio # PA13
mcu[37] += net_swclk # PA14

# Peripheral Mapping
mcu[29] += net_tim      # PA8
mcu[14] += net_spi_nss  # PA4
mcu[15] += net_spi_sck  # PA5
mcu[16] += net_spi_miso # PA6
mcu[17] += net_spi_mosi # PA7
mcu[10] += net_gpio     # PA0

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3    # VCC
can_trv[2] += gnd       # GND
can_trv[8] += gnd       # RS (High speed)
can_trv[5] += NC        # VREF - Mark as NC to fix ERC error

# CAN Connections
mcu[33] += can_trv[1]   # PA12 (TX) -> D
can_trv[4] += mcu[32]   # R -> PA11 (RX)

can_trv[7] += net_can_h # CANH
can_trv[6] += net_can_l # CANL

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd3v3
c_can_dec[2] += gnd

# Mark unused MCU pins NC
unused_pins = [2, 3, 4, 5, 6, 11, 12, 13, 18, 19, 21, 22, 25, 26, 27, 28, 30, 31, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

ERC()
