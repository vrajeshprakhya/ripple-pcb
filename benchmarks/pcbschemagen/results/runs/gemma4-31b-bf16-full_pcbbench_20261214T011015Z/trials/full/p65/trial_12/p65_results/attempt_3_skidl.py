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

# Bus Termination Logic
# Mapping: (MCU_PIN, SDRAM_PIN)
addr_map = {
    10: 23, 11: 24, 12: 25, 13: 26, 14: 29, 15: 30, 
    16: 31, 17: 32, 18: 33, 19: 34, 20: 22, 21: 35, 22: 36,
    25: 20, 26: 21 # Bank Selects BS0, BS1
}

data_map = {
    27: 2, 28: 4, 29: 5, 30: 7, 31: 8, 32: 10, 
    33: 11, 34: 13, 37: 42, 38: 44, 39: 45, 40: 47, 
    41: 48, 42: 50, 43: 51, 45: 53 # DQ0-DQ15
}

ctrl_map = {
    46: 19, 47: 18, 2: 17, 3: 16, 4: 37, 5: 39, 6: 15, 7: 38
}

# Apply termination resistors for Address Bus
for m_pin, s_pin in addr_map.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Apply termination resistors for Data Bus
for m_pin, s_pin in data_map.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Apply termination resistors for Control Bus
for m_pin, s_pin in ctrl_map.items():
    r = R_0805(value="22")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Mark unused SDRAM pins
sdram[40] += NC

ERC()
