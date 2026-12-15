from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_in = Net("NRST")

# Output Nets
tim_net = Net("TIM")
can_h = Net("CAN_H")
can_l = Net("CAN_L")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_net = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power Connections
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
for pin in [9, 24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_in
r_rst = R_0805(value="10k")
r_rst[1] += vdd3v3
r_rst[2] += nrst_in

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2 / BOOT1
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio
mcu[37] += swclk

# CAN Interface
can_tx_mcu = Net("CAN_TX_MCU")
can_rx_mcu = Net("CAN_RX_MCU")
mcu[33] += can_tx_mcu # PA12
mcu[32] += can_rx_mcu # PA11

can_trans = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trans[3] += vdd3v3
can_trans[2] += gnd
can_trans[8] += gnd    # RS to GND for high speed
can_trans[1] += can_tx_mcu
can_trans[4] += can_rx_mcu
can_trans[7] += can_h
can_trans[6] += can_l

# Decoupling for CAN Transceiver
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Other Peripherals
mcu[42] += tim_net    # PB6
mcu[15] += spi_sck    # PA5
mcu[16] += spi_miso   # PA6
mcu[17] += spi_mosi   # PA7
mcu[10] += gpio_net   # PA0

# Mark unused pins NC
unused_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

# CAN Transceiver unused pin
can_trans[5] += NC # VREF

ERC()
