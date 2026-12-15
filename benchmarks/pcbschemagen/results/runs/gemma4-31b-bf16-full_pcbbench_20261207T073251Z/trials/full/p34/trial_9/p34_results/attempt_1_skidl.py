from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_ext = Net("NRST")

# Output Nets
net_tim = Net("TIM")
net_can_h = Net("CAN_H")
net_can_l = Net("CAN_L")
net_spi_sck = Net("SPI_SCK")
net_spi_miso = Net("SPI_MISO")
net_spi_mosi = Net("SPI_MOSI")
net_gpio = Net("GPIO")
net_swdio = Net("SWDIO")
net_swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU Instance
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

# Decoupling Capacitors for MCU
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
mcu[7] += nrst_ext
r_rst_pu = R_0805(value="10k")
r_rst_pu[1] += vdd3v3
r_rst_pu[2] += nrst_ext

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += gnd
r_boot0[2] += mcu[44] # BOOT0

r_boot1 = R_0805(value="10k")
r_boot1[1] += gnd
r_boot1[2] += mcu[20] # PB2 / BOOT1

# SWD Debug Interface
mcu[34] += net_swdio # PA13
mcu[37] += net_swclk # PA14

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3 # VCC
can_trv[2] += gnd     # GND
can_trv[8] += gnd     # RS (High speed)

# MCU to Transceiver
mcu[33] += can_trv[1] # PA12 (TX) -> D
can_trv[4] += mcu[32] # R -> PA11 (RX)

# Transceiver to Bus
can_trv[7] += net_can_h
can_trv[6] += net_can_l

# Transceiver Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd3v3
c_can_dec[2] += gnd

# Other Peripherals
mcu[29] += net_tim       # PA8 -> TIM
mcu[15] += net_spi_sck   # PA5 -> SPI_SCK
mcu[16] += net_spi_miso   # PA6 -> SPI_MISO
mcu[17] += net_spi_mosi   # PA7 -> SPI_MOSI
mcu[10] += net_gpio       # PA0 -> GPIO

# Mark remaining pins NC
# (Only marking a few for brevity, but ensuring critical ones are handled)
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 25, 26, 27, 28, 30, 31, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
