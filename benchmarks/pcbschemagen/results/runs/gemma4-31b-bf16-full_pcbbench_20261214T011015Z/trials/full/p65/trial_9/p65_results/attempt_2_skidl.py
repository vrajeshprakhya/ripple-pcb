from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd = Net("VDD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Supply: TLV1117-33
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5
ldo[1] += gnd
ldo[2, 4] += vdd

# LDO Caps
cin = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd
cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd  # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd  # VSS_1, VSS_2, VSS_3, VSSA
mcu[44] += gnd             # BOOT0 to GND

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# Fix ERC: Handle unused/required pins
mcu[1] += vdd              # VBAT
mcu[2] += NC               # PC13
mcu[3] += NC               # PC14
mcu[4] += NC               # PC15
mcu[5] += NC               # PD0
mcu[6] += NC               # PD1
# Reset pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += mcu[7]         # NRST

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd    # VDD
sdram[3, 9, 43, 49] += vdd # VDDQ
sdram[28, 41, 54] += gnd   # VSS
sdram[6, 12, 46, 52] += gnd # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += sdram[pin]
    cap[2] += gnd

# Bus Termination Resistors (22 Ohm)
# Control Signals (GPIO)
ctrl_pins = {
    "CS": (18, 19), 
    "RAS": (19, 18), 
    "CAS": (20, 17), 
    "WE": (21, 16),  
    "CKE": (22, 37), 
}

for name, (m_pin, s_pin) in ctrl_pins.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Address Bus (ADDR)
addr_pins = {
    "A0": (10, 23), "A1": (11, 24), "A2": (12, 25), "A3": (13, 26),
    "A4": (14, 29), "A5": (15, 30), "A6": (16, 31), "A7": (17, 32),
    "A8": (25, 33), "A9": (26, 34), "A10": (27, 22), "A11": (28, 35), "A12": (29, 36),
    "BS0": (30, 20), "BS1": (31, 21)
}

for name, (m_pin, s_pin) in addr_pins.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Data Bus (DATA)
data_pins = {
    "DQ0": (32, 2), "DQ1": (33, 4), "DQ2": (34, 5), "DQ3": (37, 7),
    "DQ4": (38, 8), "DQ5": (39, 10), "DQ6": (40, 11), "DQ7": (41, 13),
    "DQ8": (42, 42), "DQ9": (43, 44), "DQ10": (45, 45), "DQ11": (46, 47),
    "DQ12": (10, 48), "DQ13": (11, 50), "DQ14": (12, 51), "DQ15": (13, 53),
    "LDQM": (14, 15), "UDQM": (15, 39)
}

for name, (m_pin, s_pin) in data_pins.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Clock
r_clk = R_0805(value="22")
mcu[29] += r_clk[1] # PA8 MCO
r_clk[2] += sdram[38]

# Unused SDRAM pins
sdram[40] += NC

ERC()
