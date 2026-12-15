from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_net = Net("NRST")

# Output Nets
tim_out = Net("TIM")
can_h_out = Net("CAN_H")
can_l_out = Net("CAN_L")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
spi_nss = Net("SPI_NSS")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU Instance
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# MCU Power and Ground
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
for pin_num in [1, 9, 24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_net
r_rst = R_0805(value="10k")
r_rst[1] += nrst_net
r_rst[2] += vdd3v3

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2/BOOT1
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio # PA13
mcu[37] += swclk # PA14

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3
can_trv[2] += gnd
can_trv[8] += gnd # RS to GND for high speed
can_trv[5] += NC  # VREF pin marked NC to satisfy ERC

# MCU to CAN Transceiver
mcu[33] += can_trv[1] # PA12 (TX) -> D
mcu[32] += can_trv[4] # PA11 (RX) -> R

# CAN Bus Outputs
can_trv[7] += can_h_out
can_trv[6] += can_l_out

# Decoupling for CAN Transceiver
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Peripheral Connections
mcu[42] += tim_out    # PB6 -> TIM
mcu[15] += spi_sck    # PA5 -> SPI_SCK
mcu[16] += spi_miso   # PA6 -> SPI_MISO
mcu[17] += spi_mosi   # PA7 -> SPI_MOSI
mcu[14] += spi_nss    # PA4 -> SPI_NSS
mcu[10] += gpio_out   # PA0 -> GPIO

# Unused Pins
mcu[2] += NC # PC13
mcu[3] += NC # PC14
mcu[4] += NC # PC15
mcu[5] += NC # PD0
mcu[6] += NC # PD1
mcu[11] += NC # PA1
mcu[12] += NC # PA2
mcu[13] += NC # PA3
mcu[18] += NC # PB0
mcu[19] += NC # PB1
mcu[21] += NC # PB10
mcu[22] += NC # PB11
mcu[25] += NC # PB12
mcu[26] += NC # PB13
mcu[27] += NC # PB14
mcu[28] += NC # PB15
mcu[29] += NC # PA8
mcu[30] += NC # PA9
mcu[31] += NC # PA10
mcu[38] += NC # PA15
mcu[39] += NC # PB3
mcu[40] += NC # PB4
mcu[41] += NC # PB5
mcu[43] += NC # PB7
mcu[45] += NC # PB8
mcu[46] += NC # PB9

ERC()
