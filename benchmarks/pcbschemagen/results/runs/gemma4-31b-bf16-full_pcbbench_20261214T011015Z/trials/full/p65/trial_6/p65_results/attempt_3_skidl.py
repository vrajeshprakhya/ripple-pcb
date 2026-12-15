from skidl import *

# Nets
vdd5 = Net("VDD5")
vdd33 = Net("VDD33")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Supply: TLV1117-33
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

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += vdd33 # VDDs and VBAT
mcu[23, 35, 47, 8] += gnd      # VSSs
mcu[44] += gnd                 # BOOT0
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd33

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[pin]
    c_dec[2] += gnd

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33      # VDD
sdram[3, 9, 43, 49] += vdd33   # VDDQ
sdram[28, 41, 54] += gnd       # VSS
sdram[6, 12, 46, 52] += gnd    # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    c_sd_dec = C_0805(value="100nF")
    c_sd_dec[1] += sdram[pin]
    c_sd_dec[2] += gnd

# Bus Termination Resistors (47 Ohm)
# Address Bus Mapping
addr_map = {
    10: 23, 11: 24, 12: 25, 13: 26, 14: 29, 15: 30, 
    16: 31, 17: 32, 18: 33, 19: 34, 20: 22, 21: 35, 
    22: 36, 25: 20, 26: 21
}

for mcu_pin, sd_pin in addr_map.items():
    r_term = R_0805(value="47")
    mcu[mcu_pin] += r_term[1]
    r_term[2] += sdram[sd_pin]

# Control Bus Mapping (GPIO) including Mask pins to fix ERC
ctrl_map = {
    29: 19, # PA8 -> CS
    30: 18, # PA9 -> RAS
    31: 17, # PA10 -> CAS
    32: 16, # PA11 -> WE
    33: 37, # PA12 -> CKE
    34: 38, # PA13 -> CLK
    37: 15, # PA14 -> LDQM (Fixed ERC)
    38: 39, # PA15 -> UDQM (Fixed ERC)
}

for mcu_pin, sd_pin in ctrl_map.items():
    r_term = R_0805(value="47")
    mcu[mcu_pin] += r_term[1]
    r_term[2] += sdram[sd_pin]

# Data Bus Mapping
# Find remaining available MCU pins for DQ0-DQ15
used_mcu_pins = set(addr_map.keys()) | set(ctrl_map.keys()) | {24, 36, 48, 9, 1, 23, 35, 47, 8, 44, 7}
available_mcu_pins = [p for p in range(1, 49) if p not in used_mcu_pins]
sd_data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_pin, s_pin in zip(available_mcu_pins, sd_data_pins):
    r_term = R_0805(value="47")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]

# Mark non-existent/unused pins as NC
sdram[40] += NC

ERC()
