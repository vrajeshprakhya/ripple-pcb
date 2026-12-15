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
ldo[3] += vdd5      # INPUT
ldo[1] += gnd       # ADJ/GND
ldo[2] += vdd33     # OUTPUT_1
ldo[4] += vdd33     # OUTPUT_2

# LDO Decoupling
cin = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd33
cout[2] += gnd

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd33  # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd    # VSS_1, VSS_2, VSS_3, VSSA
mcu[1] += vdd33              # VBAT

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# MCU Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += mcu[7]
r_rst[2] += gnd

r_boot = R_0805(value="10k")
r_boot[1] += mcu[44]
r_boot[2] += gnd

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33    # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd     # VSS
sdram[6, 12, 46, 52] += gnd  # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += sdram[pin]
    cap[2] += gnd

# Bus Termination Resistors (47 Ohm)
# We use a helper function to instantiate and connect
def connect_via_resistor(pin_src, pin_dst):
    r = R_0805(value="47")
    pin_src += r[1]
    r[2] += pin_dst
    return r

# Address Bus (A0-A12, BS0, BS1)
mcu_addr_pins = [10, 11, 12, 13, 14, 15, 16, 17, 29, 30, 31, 32, 33, 18, 19]
sdram_addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36, 20, 21]

for m_pin, s_pin in zip(mcu_addr_pins, sdram_addr_pins):
    connect_via_resistor(mcu[m_pin], sdram[s_pin])

# Data Bus (DQ0-DQ15)
mcu_data_pins = [21, 22, 25, 26, 27, 28, 45, 46, 40, 41, 42, 43, 2, 3, 4, 10]
sdram_data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_pin, s_pin in zip(mcu_data_pins, sdram_data_pins):
    connect_via_resistor(mcu[m_pin], sdram[s_pin])

# Control Bus
mcu_ctrl_pins = [34, 37, 38, 39, 40, 41]
sdram_ctrl_pins = [19, 18, 17, 16, 37, 38]

for m_pin, s_pin in zip(mcu_ctrl_pins, sdram_ctrl_pins):
    connect_via_resistor(mcu[m_pin], sdram[s_pin])

# Data Masks
connect_via_resistor(mcu[42], sdram[39]) # UDQM
connect_via_resistor(mcu[43], sdram[15]) # LDQM

# Unused SDRAM pin
sdram[40] += NC

ERC()
