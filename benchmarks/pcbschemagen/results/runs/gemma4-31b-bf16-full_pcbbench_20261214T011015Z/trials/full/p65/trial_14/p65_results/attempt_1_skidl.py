from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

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
mcu[24, 36, 48, 9] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd   # VSS_1, VSS_2, VSS_3, VSSA
mcu[44] += gnd              # BOOT0
mcu[7] += vdd33             # NRST pull-up (simplified)

# MCU Decoupling
for p in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33   # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd    # VSS
sdram[6, 12, 46, 52] += gnd # VSSQ

# SDRAM Decoupling
for p in [1, 3, 14, 43]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# Termination Resistors (47 Ohm for signal integrity)
term_res = lambda: R_0805(value="47")

# Address Bus Mapping (Example mapping to available MCU GPIOs)
# MCU Pin -> Resistor -> SDRAM Pin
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

for mcu_p, sd_p in addr_map.items():
    r = term_res()
    mcu[mcu_p] += r[1]
    r[2] += sdram[sd_p]

# Data Bus Mapping
data_map = {
    27: 2,  # PB14 -> DQ0
    28: 4,  # PB15 -> DQ1
    29: 5,  # PA8 -> DQ2
    30: 7,  # PA9 -> DQ3
    31: 8,  # PA10 -> DQ4
    32: 10, # PA11 -> DQ5
    33: 11, # PA12 -> DQ6
    34: 13, # PA13 -> DQ7
    37: 42, # PA14 -> DQ8
    38: 44, # PA15 -> DQ9
    39: 45, # PB3 -> DQ10
    40: 47, # PB4 -> DQ11
    41: 48, # PB5 -> DQ12
    42: 50, # PB6 -> DQ13
    43: 51, # PB7 -> DQ14
    45: 53, # PB8 -> DQ15
}

for mcu_p, sd_p in data_map.items():
    r = term_res()
    mcu[mcu_p] += r[1]
    r[2] += sdram[sd_p]

# Control Bus Mapping
ctrl_map = {
    46: 19, # PB9 -> CS
    2: 18,  # PC13 -> RAS
    3: 17,  # PC14 -> CAS
    4: 16,  # PC15 -> WE
    5: 37,  # PD0 -> CKE
    6: 38,  # PD1 -> CLK
}

for mcu_p, sd_p in ctrl_map.items():
    r = term_res()
    mcu[mcu_p] += r[1]
    r[2] += sdram[sd_p]

# SDRAM Mask pins to VDD33 (Disabled)
sdram[15] += vdd33 # LDQM
sdram[39] += vdd33 # UDQM

# Unused pins
sdram[40] += NC

ERC()
