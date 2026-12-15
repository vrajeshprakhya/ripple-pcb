from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD3_3")

# Passives Templates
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
mcu[23, 35, 47, 8] += gnd    # VSS_1, VSS_2, VSS_3, VSSA

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# MCU Reset and Boot
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd33

r_boot = R_0805(value="10k")
mcu[44] += r_boot[1]
r_boot[2] += gnd

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33 # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd # VSS
sdram[6, 12, 46, 52] += gnd # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += sdram[pin]
    cap[2] += gnd

# Clock Connection: MCU PA8 (pin 29) to SDRAM CLK (pin 38)
res_clk = R_0805(value="47")
mcu[29] += res_clk[1]
res_clk[2] += sdram[38]

# Bus Termination Resistors (47 Ohm)
# Address Bus: MCU PA0-PA12 -> SDRAM A0-A12
mcu_addr_pins = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
sdram_addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36]

for m_pin, s_pin in zip(mcu_addr_pins, sdram_addr_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Data Bus: MCU PB0-PB15 -> SDRAM DQ0-DQ15
mcu_data_pins = [18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 37]
sdram_data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_pin, s_pin in zip(mcu_data_pins, sdram_data_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Control Bus
mcu_ctrl_pins = [38, 39, 40, 41, 42, 43, 45]
sdram_ctrl_pins = [16, 17, 18, 19, 37, 20, 21] # WE, CAS, RAS, CS, CKE, BS0, BS1

for m_pin, s_pin in zip(mcu_ctrl_pins, sdram_ctrl_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Mask pins and NC
sdram[15] += NC # LDQM
sdram[39] += NC # UDQM
sdram[40] += NC # NC pin

# Explicitly mark all other MCU pins as NC
all_mcu_pins = set(range(1, 49))
used_mcu_pins = {24, 36, 48, 9, 23, 35, 47, 8, 7, 44, 29}
used_mcu_pins.update(mcu_addr_pins)
used_mcu_pins.update(mcu_data_pins)
used_mcu_pins.update(mcu_ctrl_pins)

for pin in all_mcu_pins:
    if pin not in used_mcu_pins:
        mcu[pin] += NC

ERC()
