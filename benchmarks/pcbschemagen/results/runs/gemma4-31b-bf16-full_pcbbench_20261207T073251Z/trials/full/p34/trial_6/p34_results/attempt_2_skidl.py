from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
nrst_in = Net("NRST")

# Output Nets
tim_out = Net("TIM")
can_h = Net("CAN_H")
can_l = Net("CAN_L")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio_out = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU Instance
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

# Decoupling Capacitors for MCU
for pin in [1, 9, 24, 36, 48]:
    cap = C_0805(value="100nF")
    cap[1] += vdd3v3
    cap[2] += gnd

# Reset Circuit
mcu[7] += nrst_in
r_reset = R_0805(value="10k")
r_reset[1] += vdd3v3
r_reset[2] += nrst_in

# Boot Configuration
r_boot0 = R_0805(value="10k")
r_boot0[1] += mcu[44] # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += mcu[20] # PB2 (BOOT1)
r_boot1[2] += gnd

# SWD Interface
mcu[34] += swdio # PA13
mcu[37] += swclk # PA14

# Peripheral Mapping
mcu[29] += tim_out   # PA8
mcu[15] += spi_sck    # PA5
mcu[16] += spi_miso   # PA6
mcu[17] += spi_mosi   # PA7
mcu[10] += gpio_out   # PA0

# CAN Transceiver
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd3v3 # VCC
can_trv[2] += gnd     # GND
can_trv[8] += gnd     # RS (High speed)
can_trv[5] += NC      # VREF (Unused output)

# CAN MCU Connections
mcu[32] += can_trv[4] # PA11 (RX) -> TRV Pin 4 (R)
mcu[33] += can_trv[1] # PA12 (TX) -> TRV Pin 1 (D)

# CAN Bus Outputs
can_trv[7] += can_h
can_trv[6] += can_l

# Transceiver Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd3v3
c_can[2] += gnd

# Unused MCU Pins
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 18, 19, 21, 22, 25, 26, 27, 28, 30, 31, 38, 39, 40, 41, 42, 43, 45, 46] += NC

ERC()
