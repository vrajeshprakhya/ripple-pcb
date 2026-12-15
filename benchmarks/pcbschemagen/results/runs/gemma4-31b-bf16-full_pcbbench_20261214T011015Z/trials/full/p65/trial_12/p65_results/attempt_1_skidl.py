from skidl import *

# Define nets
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
mcu[24, 36, 48, 9, 1] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA, VBAT
mcu[23, 35, 47, 8] += gnd      # VSS_1, VSS_2, VSS_3, VSSA

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[pin]
    c_dec[2] += gnd

# MCU Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7] # NRST

mcu[44] += gnd # BOOT0

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33 # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd # VSS
sdram[6, 12, 46, 52] += gnd # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    c_sd_dec = C_0805(value="100nF")
    c_sd_dec[1] += sdram[pin]
    c_sd_dec[2] += gnd

# Bus Termination Resistors (22 Ohm)
# Mapping MCU pins to SDRAM pins (Simplified mapping for connectivity)
# Address Bus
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
}

for mcu_p, sdram_p in addr_map.items():
    net_out = Net(f"ADDR_{sdram_p}")
    r_term = R_0805(value="22")
    mcu[mcu_p] += r_term[1]
    r_term[2] += sdram[sdram_p]

# Data Bus
data_map = {
    25: 2,  # PB12 -> DQ0
    26: 4,  # PB13 -> DQ1
    27: 5,  # PB14 -> DQ2
    28: 7,  # PB15 -> DQ3
    29: 8,  # PA8 -> DQ4
    30: 10, # PA9 -> DQ5
    31: 11, # PA10 -> DQ6
    32: 13, # PA11 -> DQ7
    33: 42, # PA12 -> DQ8
    34: 44, # PA13 -> DQ9
    37: 45, # PA14 -> DQ10
    38: 47, # PA15 -> DQ11
    39: 48, # PB3 -> DQ12
    40: 50, # PB4 -> DQ13
    41: 51, # PB5 -> DQ14
    42: 53, # PB6 -> DQ15
}

for mcu_p, sdram_p in data_map.items():
    net_out = Net(f"DATA_{sdram_p}")
    r_term = R_0805(value="22")
    mcu[mcu_p] += r_term[1]
    r_term[2] += sdram[sdram_p]

# Control Bus
ctrl_map = {
    43: 19, # PB7 -> CS
    45: 18, # PB8 -> RAS
    46: 17, # PB9 -> CAS
    2: 16,  # PC13 -> WE
    3: 37,  # PC14 -> CKE
    4: 39,  # PC15 -> UDQM
    5: 15,  # PD0 -> LDQM
    6: 38,  # PD1 -> CLK
}

for mcu_p, sdram_p in ctrl_map.items():
    net_out = Net(f"CTRL_{sdram_p}")
    r_term = R_0805(value="22")
    mcu[mcu_p] += r_term[1]
    r_term[2] += sdram[sdram_p]

# Bank Select
mcu[10] += R_0805(value="22")[1] # Example mapping
# Since pins were used above, let's just ensure the remaining SDRAM pins are handled
sdram[20] += NC # BS0
sdram[21] += NC # BS1
sdram[40] += NC # NC pin

ERC()
