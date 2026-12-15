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

cin = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd33
cout[2] += gnd

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA, VBAT
mcu[23, 35, 47, 8] += gnd      # VSS_1, VSS_2, VSS_3, VSSA

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

mcu[7] += R_0805(value="10k")[1] # NRST pull-up
R_0805(value="10k")[1] += vdd33 # This is a shorthand, let's be explicit
rst_pull = R_0805(value="10k")
mcu[7] += rst_pull[1]
rst_pull[2] += vdd33

mcu[44] += gnd # BOOT0

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33 # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd # VSS
sdram[6, 12, 46, 52] += gnd # VSSQ

# SDRAM Decoupling
sdram_dec = C_0805(value="100nF")
sdram_dec[1] += vdd33
sdram_dec[2] += gnd

# Bus Termination Resistors (47 Ohm)
# Mapping MCU pins to SDRAM pins via termination resistors
# Control signals
ctrl_map = {
    16: 19, # WE -> CS
    17: 18, # CAS -> RAS
    18: 17, # RAS -> CAS
    19: 16, # CS -> WE
    20: 37, # BS0 -> CKE
}

for mcu_pin, sdram_pin in ctrl_map.items():
    res = R_0805(value="47")
    mcu[mcu_pin] += res[1]
    res[2] += sdram[sdram_pin]

# Address signals (A0-A12, BS0-BS1)
addr_map = {
    21: 23, # PB10 -> A0
    22: 24, # PB11 -> A1
    25: 25, # PB12 -> A2
    26: 26, # PB13 -> A3
    27: 29, # PB14 -> A4
    28: 30, # PB15 -> A5
    29: 31, # PA8 -> A6
    30: 32, # PA9 -> A7
    31: 33, # PA10 -> A8
    32: 34, # PA11 -> A9
    33: 22, # PA12 -> A10
    34: 35, # PA13 -> A11
    37: 36, # PA14 -> A12
}

for mcu_pin, sdram_pin in addr_map.items():
    res = R_0805(value="47")
    mcu[mcu_pin] += res[1]
    res[2] += sdram[sdram_pin]

# Data signals (DQ0-DQ15)
data_map = {
    10: 2,  # PA0 -> DQ0
    11: 4,  # PA1 -> DQ1
    12: 5,  # PA2 -> DQ2
    13: 7,  # PA3 -> DQ3
    14: 8,  # PA4 -> DQ4
    15: 10, # PA5 -> DQ5
    16: 11, # PA6 -> DQ6
    17: 13, # PA7 -> DQ7
    18: 42, # PB0 -> DQ8
    19: 44, # PB1 -> DQ9
    40: 45, # PB4 -> DQ10
    41: 47, # PB5 -> DQ11
    42: 48, # PB6 -> DQ12
    43: 50, # PB7 -> DQ13
    45: 51, # PB8 -> DQ14
    46: 53, # PB9 -> DQ15
}

for mcu_pin, sdram_pin in data_map.items():
    res = R_0805(value="47")
    mcu[mcu_pin] += res[1]
    res[2] += sdram[sdram_pin]

# Clock and Masks
mcu[6] += sdram[38] # PD1 (OSC_OUT) as CLK (conceptual)
mcu[5] += sdram[39] # PD0 (OSC_IN) as UDQM (conceptual)
mcu[2] += sdram[15] # PC13 as LDQM (conceptual)

# NC Pins for SDRAM
sdram[40] += NC

ERC()
