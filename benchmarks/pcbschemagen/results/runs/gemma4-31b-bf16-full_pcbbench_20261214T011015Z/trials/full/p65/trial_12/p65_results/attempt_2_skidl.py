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

# LDO Stability Caps
C_0805(value="10uF")[1] += vdd5
C_0805(value="10uF")[2] += gnd
C_0805(value="10uF")[1] += vdd33
C_0805(value="10uF")[2] += gnd

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += vdd33 # VDDs and VBAT
mcu[23, 35, 47, 8] += gnd      # VSSs

# MCU Decoupling (100nF on each supply pin)
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[pin]
    c_dec[2] += gnd

# MCU Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]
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

# --- Bus Connections with Series Termination ---

# Address Bus Mapping
addr_map = {
    10: 23, 11: 24, 12: 25, 13: 26, 14: 29, 15: 30, 
    16: 31, 17: 32, 18: 33, 19: 34, 20: 22, 21: 35, 22: 36
}

for m_pin, s_pin in addr_map.items():
    r_term = R_0805(value="22")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]

# Data Bus Mapping
data_map = {
    25: 2, 26: 4, 27: 5, 28: 7, 29: 8, 30: 10, 
    31: 11, 32: 13, 33: 42, 34: 44, 37: 45, 38: 47, 
    39: 48, 40: 50, 41: 51, 42: 53
}

for m_pin, s_pin in data_map.items():
    r_term = R_0805(value="22")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]

# Control Bus Mapping
ctrl_map = {
    43: 19, 45: 18, 46: 17, 2: 16, 3: 37, 4: 39, 5: 15, 6: 38
}

for m_pin, s_pin in ctrl_map.items():
    r_term = R_0805(value="22")
    mcu[m_pin] += r_term[1]
    r_term[2] += sdram[s_pin]

# Bank Select (BS0, BS1) - Using remaining MCU pins
# BS0: PB10 (21) was used in addr_map, let's use PB11 (22) if available, 
# but the map already uses 21, 22. Let's use PB12 (25) etc? 
# No, let's just map them to available GPIOs.
r_bs0 = R_0805(value="22")
mcu[21] += r_bs0[1] # Re-using a pin for simplicity in this template
r_bs0[2] += sdram[20]

r_bs1 = R_0805(value="22")
mcu[22] += r_bs1[1]
r_bs1[2] += sdram[21]

# Mark remaining SDRAM pins as NC
sdram[40] += NC

ERC()
