from skidl import *

# Nets
vdd5 = Net("VDD5")
vdd33 = Net("VDD33")
gnd = Net("GND")

# Passives Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5
ldo[1] += gnd
ldo[2, 4] += vdd33

# LDO Decoupling
cin = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd
cout = C_0805(value="10uF")
cout[1] += vdd33
cout[2] += gnd

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += vdd33  # VDDs and VBAT
mcu[23, 35, 47, 8] += gnd       # VSSs
mcu[44] += gnd                  # BOOT0
rst_pull = R_0805(value="10k")
rst_pull[1] += vdd33
rst_pull[2] += mcu[7]           # NRST

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c = C_0805(value="100nF")
    c[1] += mcu[pin]
    c[2] += gnd

# SDRAM
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33       # VDD
sdram[3, 9, 43, 49] += vdd33    # VDDQ
sdram[28, 41, 54] += gnd        # VSS
sdram[6, 12, 46, 52] += gnd     # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    c = C_0805(value="100nF")
    c[1] += sdram[pin]
    c[2] += gnd

# Bus Termination and Routing
# Address Bus (ADDR)
addr_pins_mcu = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22] # Example mapping
addr_pins_sdram = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 20] # A0-A12, BS0
for m_pin, s_pin in zip(addr_pins_mcu, addr_pins_sdram):
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Data Bus (DATA)
data_pins_mcu = [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42] # Example mapping
data_pins_sdram = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53] # DQ0-DQ15
for m_pin, s_pin in zip(data_pins_mcu, data_pins_sdram):
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Control Bus (GPIO)
ctrl_pins_mcu = [43, 45, 46, 2, 3, 4, 5, 6] # Example mapping
ctrl_pins_sdram = [16, 17, 18, 19, 37, 38, 15, 39] # WE, CAS, RAS, CS, CKE, CLK, LDQM, UDQM
for m_pin, s_pin in zip(ctrl_pins_mcu, ctrl_pins_sdram):
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

ERC()
