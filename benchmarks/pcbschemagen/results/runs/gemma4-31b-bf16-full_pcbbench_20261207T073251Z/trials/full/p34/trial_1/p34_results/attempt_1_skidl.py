from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_ext = Net("NRST")

# Output Nets
tim_net = Net("TIM")
can_h_net = Net("CAN_H")
can_l_net = Net("CAN_L")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_net = Net("GPIO")

# Debug Nets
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
for pin_vdd in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_ext
r_rst = R_0805(value="10k")
r_rst[1] += vdd3v3
r_rst[2] += nrst_ext
c_rst = C_0805(value="100nF")
c_rst[1] += nrst_ext
c_rst[2] += gnd

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += gnd
r_boot0[2] += mcu[44] # BOOT0

r_boot1 = R_0805(value="10k")
r_boot1[1] += gnd
r_boot1[2] += mcu[20] # PB2/BOOT1

# SWD Interface
mcu[34] += swdio
mcu[37] += swclk

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3
can_trv[2] += gnd
can_trv[8] += gnd # RS to GND for high speed

# CAN Connections: MCU PA12(TX) -> TRV D(TXD), TRV R(RXD) -> MCU PA11(RX)
mcu[33] += can_trv[1] 
can_trv[4] += mcu[32]

can_trv[7] += can_h_net
can_trv[6] += can_l_net

# Decoupling for CAN Transceiver
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Peripheral Routing
mcu[42] += tim_net     # PB6 -> TIM
mcu[15] += spi_sck     # PA5 -> SPI_SCK
mcu[16] += spi_miso    # PA6 -> SPI_MISO
mcu[17] += spi_mosi    # PA7 -> SPI_MOSI
mcu[10] += gpio_net    # PA0 -> GPIO

# Unused pins mark NC (only existing pins)
# For brevity in this system, we focus on used pins. 
# Remaining GPIOs are left floating as per standard MCU practice unless specified.

ERC()
