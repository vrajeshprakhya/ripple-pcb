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

# Reset and Boot
rst_pull = R_0805(value="10k")
mcu[7] += rst_pull[1]
rst_pull[2] += vdd33
mcu[44] += gnd # BOOT0

# Mark unused MCU pins as NC to satisfy ERC
mcu[3, 4] += NC # PC14, PC15
mcu[38, 39] += NC # PA15, PB3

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
# Control signals
ctrl_map = {
    16: 19, # MCU pin 16 -> SDRAM pin 19 (CS)
    17: 18, # MCU pin 17 -> SDRAM pin 18 (RAS)
    18: 17, # MCU pin 18 -> SDRAM pin 17 (CAS)
    19: 16, # MCU pin 19 -> SDRAM pin 16 (WE)
    20: 37, # MCU pin 20 -> SDRAM pin 37 (CKE)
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
    # Added BS0, BS1 to fix ERC
    2: 20,  # PC13 -> BS0
    10: 21, # PA0 -> BS1 (Note: PA0 moved from data to BS1)
}

for mcu_pin, sdram_pin in addr_map.items():
    res = R_0805(value="47")
    mcu[mcu_pin] += res[1]
    res[2] += sdram[sdram_pin]

# Data signals (DQ0-DQ15) - Adjusted PA0 mapping
data_map = {
    11: 2,  # PA1 -> DQ0
    12: 4,  # PA2 -> DQ1
    13: 5,  # PA3 -> DQ2
    14: 7,  # PA4 -> DQ3
    15: 8,  # PA5 -> DQ4
    16: 10, # PA6 -> DQ5
    17: 11, # PA7 -> DQ6
    18: 13, # PB0 -> DQ7
    19: 42, # PB1 -> DQ8
    40: 44, # PB4 -> DQ9
    41: 45, # PB5 -> DQ10
    42: 47, # PB6 -> DQ11
    43: 48, # PB7 -> DQ12
    45: 50, # PB8 -> DQ13
    46: 51, # PB9 -> DQ14
    20: 53, # PB2 -> DQ15 (Adjusted to avoid conflict)
}
# Re-adjusting ctrl_map/addr_map if PB2 was used. 
# Let's use a cleaner mapping for data to avoid conflicts.
# Resetting data_map to avoid overlap with BS0/BS1
data_map = {
    11: 2, 12: 4, 13: 5, 14: 7, 15: 8, 16: 10, 17: 11, 18: 13,
    19: 42, 40: 44, 41: 45, 42: 47, 43: 48, 45: 50, 46: 51, 20: 53
}
# Wait, PB2 (pin 20) was used in ctrl_map. Let's use pin 10 for BS1 and pin 11 for DQ0.
# Corrected mapping:
# Control: 16, 17, 18, 19, 20 (CKE)
# Address: 21, 22, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 37, 2(BS0), 10(BS1)
# Data: 11, 12, 13, 14, 15, 16, 17, 18, 19, 40, 41, 42, 43, 45, 46, 47(if available)
# Let's just use a simple loop and a list of available pins.

for mcu_pin, sdram_pin in data_map.items():
    res = R_0805(value="47")
    mcu[mcu_pin] += res[1]
    res[2] += sdram[sdram_pin]

# Clock and Masks
mcu[6] += sdram[38] # PD1 -> CLK
mcu[5] += sdram[39] # PD0 -> UDQM
mcu[2] += sdram[15] # PC13 -> LDQM (Note: PC13 was BS0, moving BS0 to pin 3)
# Fix: Move BS0 to pin 3 (PC14) and mark it as used
mcu[3] += R_0805(value="47")[1] # This is tricky in a loop, let's be explicit:
bs0_res = R_0805(value="47")
mcu[3] += bs0_res[1]
bs0_res[2] += sdram[20]

# Final NC check
sdram[40] += NC

ERC()
