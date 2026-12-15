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
    10: 23, # PA0 -> A0
    11: 24, # PA1 -> A1
    12: 25, # PA2 -> A2
    13: 26, # PA3 -> A3
    14: 29, # PA4 -> A4
    15: 30, # PA5 -> A5
    16: 31, # PA6 -> A6
    17: 32, # PA7 -> A7
    18: 33, # PB0 -> A8
    19: 34, # PB1 -> A9
    20: 22, # PB2 -> A10
    21: 35, # PB10 -> A11
    22: 36, # PB11 -> A12
    25: 20, # PB12 -> BS0
    26: 21, # PB13 -> BS1
}

for mcu_pin, sd_pin in addr_map.items():
    r_term = R_0805(value="47")
    mcu[mcu_pin] += r_term[1]
    r_term[2] += sdram[sd_pin]

# Control Bus Mapping
ctrl_map = {
    29: 19, # PA8 -> CS
    30: 18, # PA9 -> RAS
    31: 17, # PA10 -> CAS
    32: 16, # PA11 -> WE
    33: 37, # PA12 -> CKE
    34: 38, # PA13 -> CLK
}

for mcu_pin, sd_pin in ctrl_map.items():
    r_term = R_0805(value="47")
    mcu[mcu_pin] += r_term[1]
    r_term[2] += sdram[sd_pin]

# Data Mask Mapping (Fixing ERC)
mask_map = {
    37: 15, # PA14 -> LDQM
    38: 39, # PA15 -> UDQM
}

for mcu_pin, sd_pin in mask_map.items():
    r_term = R_0805(value="47")
    mcu[mcu_pin] += r_term[1]
    r_term[2] += sdram[sd_pin]

# Data Bus Mapping
# Calculate remaining pins for data
used_mcu_pins = set(addr_map.keys()) | set(ctrl_map.keys()) | set(mask_map.keys()) | \
                {24, 36, 48, 9, 1, 23, 35, 47, 8, 44, 7}
available_mcu_pins = [p for p in range(1, 49) if p not in used_mcu_pins]
sd_data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_pin, s_pin in zip(available_mcu_pins, sd_data_pins):
    r_term = R_0805(value="47")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]

# Mark unused SDRAM pins as NC
sdram[40] += NC

ERC()
