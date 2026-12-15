from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# Output Nets (Bus groups)
gpio_net = Net("GPIO")
addr_net = Net("ADDR")
data_net = Net("DATA")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Power Supply
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5
ldo[1] += gnd
ldo[2, 4] += vdd33

# LDO Caps
cin = C_0805(value="10uF")
cout = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd
cout[1] += vdd33
cout[2] += gnd

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd33  # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd    # VSS_1, VSS_2, VSS_3, VSSA
mcu[1] += vdd33              # VBAT
mcu[44] += gnd               # BOOT0

# MCU Reset
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd33
    c_dec[2] += gnd

# SDRAM
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33    # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd     # VSS
sdram[6, 12, 46, 52] += gnd  # VSSQ
sdram[40] += NC              # Pin 40 is NC

# SDRAM Decoupling
for p in [1, 14, 27, 3, 9, 43, 49]:
    c_sd_dec = C_0805(value="100nF")
    c_sd_dec[1] += vdd33
    c_sd_dec[2] += gnd

# Bus Termination Resistors (Series)
# Control Bus (GPIO)
ctrl_pins = [16, 17, 18, 19, 20, 21, 37, 38, 15, 39] # WE, CAS, RAS, CS, BS0, BS1, CKE, CLK, LDQM, UDQM
mcu_ctrl_pins = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19] # Example mapping

for m_pin, s_pin in zip(mcu_ctrl_pins, ctrl_pins):
    r_term = R_0805(value="47")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]
    r_term[2] += gpio_net

# Address Bus (ADDR)
addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36] # A0-A12
mcu_addr_pins = [20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34] # Example mapping

for m_pin, s_pin in zip(mcu_addr_pins, addr_pins):
    r_term = R_0805(value="47")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]
    r_term[2] += addr_net

# Data Bus (DATA)
data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53] # DQ0-DQ15
mcu_data_pins = [37, 38, 39, 40, 41, 42, 43, 45, 46, 2, 3, 4, 5, 6, 10, 11] # Example mapping (adjusted for available)

for m_pin, s_pin in zip(mcu_data_pins, data_pins):
    r_term = R_0805(value="47")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]
    r_term[2] += data_net

ERC()
