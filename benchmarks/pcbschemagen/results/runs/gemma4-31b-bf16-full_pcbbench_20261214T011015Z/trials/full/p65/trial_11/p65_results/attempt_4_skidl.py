from skidl import *

# Define Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Section ---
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

# --- MCU Section ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd   # VSS_1, VSS_2, VSS_3, VSSA
mcu[44] += gnd              # BOOT0
mcu[1] += vdd33             # VBAT

# Reset pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]

# Decoupling for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# --- SDRAM Section ---
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33   # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd     # VSS
sdram[6, 12, 46, 52] += gnd  # VSSQ

# Decoupling for SDRAM
for pin in [1, 3, 9, 14, 27, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += sdram[pin]
    cap[2] += gnd

# --- Bus Connections with Termination ---
def add_term_res(m_pin, s_pin):
    r = R_0805(value="47")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Address Bus (A0-A12 + BS0-BS1)
addr_pins_mcu = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26]
addr_pins_sdram = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 22, 20, 21]

for m_pin, s_pin in zip(addr_pins_mcu, addr_pins_sdram):
    add_term_res(m_pin, s_pin)

# Data Bus (DQ0-DQ15 + Mask)
data_pins_mcu = [21, 22, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42]
data_pins_sdram = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53, 15, 39]

for m_pin, s_pin in zip(data_pins_mcu, data_pins_sdram):
    add_term_res(m_pin, s_pin)

# Control Bus (CS, RAS, CAS, WE, CKE, CLK)
ctrl_pins_mcu = [43, 45, 46, 2, 3, 4] 
ctrl_pins_sdram = [19, 18, 17, 16, 37, 38]

for m_pin, s_pin in zip(ctrl_pins_mcu, ctrl_pins_sdram):
    add_term_res(m_pin, s_pin)

# --- ERC Cleanup ---
# Mark unused SDRAM pin
sdram[40] += NC

# Mark unused MCU pins as NC to avoid ERC warnings
# All pins from 1 to 48 except those used above
used_mcu_pins = {1, 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48}
# Note: The logic above uses a set for clarity. Let's explicitly NC the ones flagged by ERC.
mcu[5] += NC # PD0-OSC_IN
mcu[6] += NC # PD1-OSC_OUT

# Also NC other potentially unused pins to be safe
for p in range(1, 49):
    if p not in used_mcu_pins:
        mcu[p] += NC

ERC()
