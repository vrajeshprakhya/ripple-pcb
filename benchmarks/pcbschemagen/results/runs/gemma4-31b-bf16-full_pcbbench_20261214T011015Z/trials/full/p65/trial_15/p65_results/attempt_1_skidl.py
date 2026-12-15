from skidl import *

# Nets
vdd5 = Net("VDD5")
vdd33 = Net("VDD33")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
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
c_filt = C_0805(value="100nF")
c_filt[1] += vdd33
c_filt[2] += gnd

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA, VBAT
mcu[23, 35, 47, 8] += gnd      # VSS_1, VSS_2, VSS_3, VSSA
mcu[44] += gnd                 # BOOT0
mcu[7] += R_0805(value="10k") # NRST pullup
# (The resistor needs the other end connected)
# Creating a specific instance for the pullup
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd33

# MCU Decoupling
for p in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# SDRAM
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33      # VDD
sdram[3, 9, 43, 49] += vdd33   # VDDQ
sdram[28, 41, 54] += gnd       # VSS
sdram[6, 12, 46, 52] += gnd    # VSSQ

# SDRAM Decoupling
for p in [1, 14, 27, 3, 9, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# Bus Termination Resistors (47 Ohm)
R_TERM = R_0805(value="47", TEMPLATE)

# Address Bus: MCU PA0-PA12 -> SDRAM A0-A12
# MCU pins: 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 (approx mapping)
# SDRAM pins: 23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36
addr_mcu = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
addr_sdram = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36]

for m_pin, s_pin in zip(addr_mcu, addr_sdram):
    r = R_TERM()
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Data Bus: MCU PB0-PB15 -> SDRAM DQ0-DQ15
# MCU pins: 18, 19, 20, 21, 22, 25, 26, 27, 28, 45, 46, 40, 39, 38, 41, 42 (approx mapping)
# SDRAM pins: 2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53
data_mcu = [18, 19, 20, 21, 22, 25, 26, 27, 28, 45, 46, 40, 39, 38, 41, 42]
data_sdram = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_pin, s_pin in zip(data_mcu, data_sdram):
    r = R_TERM()
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]

# Control Bus
# CS: MCU PA13 (34) -> SDRAM CS (19)
r_cs = R_TERM()
mcu[34] += r_cs[1]
r_cs[2] += sdram[19]

# RAS: MCU PA14 (37) -> SDRAM RAS (18)
r_ras = R_TERM()
mcu[37] += r_ras[1]
r_ras[2] += sdram[18]

# CAS: MCU PA15 (38) -> SDRAM CAS (17)
r_cas = R_TERM()
mcu[38] += r_cas[1]
r_cas[2] += sdram[17]

# WE: MCU PB3 (39) -> SDRAM WE (16)
r_we = R_TERM()
mcu[39] += r_we[1]
r_we[2] += sdram[16]

# CKE: MCU PB4 (40) -> SDRAM CKE (37)
r_cke = R_TERM()
mcu[40] += r_cke[1]
r_cke[2] += sdram[37]

# CLK: MCU PB5 (41) -> SDRAM CLK (38)
r_clk = R_TERM()
mcu[41] += r_clk[1]
r_clk[2] += sdram[38]

# Bank Select
# BS0: MCU PB6 (42) -> SDRAM BS0 (20)
r_bs0 = R_TERM()
mcu[42] += r_bs0[1]
r_bs0[2] += sdram[20]

# BS1: MCU PB7 (43) -> SDRAM BS1 (21)
r_bs1 = R_TERM()
mcu[43] += r_bs1[1]
r_bs1[2] += sdram[21]

# Data Masks
sdram[15] += NC # LDQM
sdram[39] += NC # UDQM
sdram[40] += NC # NC pin

ERC()
