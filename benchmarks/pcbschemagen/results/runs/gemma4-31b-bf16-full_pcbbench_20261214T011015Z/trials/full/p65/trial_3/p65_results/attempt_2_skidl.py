from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5      # INPUT
ldo[1] += gnd       # ADJ/GND
ldo[2, 4] += vdd33  # OUTPUT_1, OUTPUT_2

c_in = C_0805(value="10uF")
c_in[1] += vdd5
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd33
c_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24, 36, 48, 9, 1] += vdd33  # VDD_1, VDD_2, VDD_3, VDDA, VBAT
mcu[23, 35, 47, 8] += gnd       # VSS_1, VSS_2, VSS_3, VSSA

# Decoupling for MCU
for p in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7] # NRST

r_boot = R_0805(value="10k")
r_boot[1] += mcu[44] # BOOT0
r_boot[2] += gnd

# --- SDRAM ---
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
# Power
sdram[1, 14, 27] += vdd33    # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd      # VSS
sdram[6, 12, 46, 52] += gnd   # VSSQ

# Decoupling for SDRAM
for p in [1, 3, 14, 43]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# --- Bus Termination and Connections ---
def connect_terminated(mcu_pin, sdram_pin):
    r = R_0805(value="22")
    mcu[mcu_pin] += r[1]
    r[2] += sdram[sdram_pin]

# Address Bus (A0-A12, BS0-BS1)
addr_map = {
    10: 23, 11: 24, 12: 25, 13: 26, 14: 29, 
    15: 30, 16: 31, 17: 32, 18: 33, 19: 34, 
    20: 35, 21: 22, 22: 36, 25: 20, 26: 21
}
for m_p, s_p in addr_map.items():
    connect_terminated(m_p, s_p)

# Data Bus (DQ0-DQ15)
data_map = {
    29: 2, 30: 4, 31: 5, 32: 7, 33: 8, 
    34: 10, 35: 11, 37: 13, 38: 42, 39: 44, 
    40: 45, 41: 47, 42: 48, 43: 50, 45: 51, 
    46: 53
}
for m_p, s_p in data_map.items():
    connect_terminated(m_p, s_p)

# Control Bus
ctrl_map = {
    14: 19, # PA4 -> CS
    15: 18, # PA5 -> RAS
    16: 17, # PA6 -> CAS
    17: 16, # PA7 -> WE
    18: 37, # PB0 -> CKE
    19: 38, # PB1 -> CLK
    20: 15, # PB2 -> LDQM
    21: 39  # PB10 -> UDQM
}
for m_p, s_p in ctrl_map.items():
    connect_terminated(m_p, s_p)

# --- ERC Fixes: Mark all unused pins as NC ---
# SDRAM unused
sdram[40] += NC

# MCU unused pins
# Used pins: 1, 7, 8, 9, 10-22, 23-26, 29-43, 44, 45-48
used_mcu_pins = {1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 
                 23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 
                 41, 42, 43, 44, 45, 46, 47, 48}

for pin_num in range(1, 49):
    if pin_num not in used_mcu_pins:
        mcu[pin_num] += NC

ERC()
