from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_in = Net("NRST")

# Output Nets
tim_out = Net("TIM")
can_h_out = Net("CANH")
can_l_out = Net("CANL")
spi_out = Net("SPI")
gpio_out = Net("GPIO")
swdio_out = Net("SWDIO")
swclk_out = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
mcu[24] += vdd3v3  # VDD_1
mcu[36] += vdd3v3  # VDD_2
mcu[48] += vdd3v3  # VDD_3
mcu[9] += vdd3v3   # VDDA
mcu[1] += vdd3v3   # VBAT

mcu[23] += gnd     # VSS_1
mcu[35] += gnd     # VSS_2
mcu[47] += gnd     # VSS_3
mcu[8] += gnd      # VSSA

# Decoupling Capacitors for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset and Boot
mcu[7] += nrst_in
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44]
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20]
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio_out
mcu[37] += swclk_out

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed mode
can_trv[5] += NC  # VREF - Mark NC to fix ERC

# CAN MCU connections (using PA11/PA12)
mcu[33] += can_trv[1] # PA12 (TX) -> D
can_trv[4] += mcu[32] # R -> PA11 (RX)

can_trv[7] += can_h_out
can_trv[6] += can_l_out

# CAN Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Peripheral Outputs
mcu[42] += tim_out   # PB6 (TIM4_CH1)
mcu[15] += spi_out   # PA5 (SPI1_SCK)
mcu[16] += spi_out   # PA6 (SPI1_MISO)
mcu[17] += spi_out   # PA7 (SPI1_MOSI)
mcu[10] += gpio_out  # PA0

# Unused Pins
mcu[2] += NC
mcu[3] += NC
mcu[4] += NC
mcu[5] += NC
mcu[6] += NC
mcu[11] += NC
mcu[12] += NC
mcu[13] += NC
mcu[14] += NC
mcu[18] += NC
mcu[19] += NC
mcu[21] += NC
mcu[22] += NC
mcu[25] += NC
mcu[26] += NC
mcu[27] += NC
mcu[28] += NC
mcu[29] += NC
mcu[30] += NC
mcu[31] += NC
mcu[38] += NC
mcu[39] += NC
mcu[40] += NC
mcu[41] += NC
mcu[43] += NC
mcu[45] += NC
mcu[46] += NC

ERC()
