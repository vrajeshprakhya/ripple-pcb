from skidl import *

# Define Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# Output nets for external monitoring/connection
gpio_net = Net("GPIO")
addr_net = Net("ADDR")
data_net = Net("DATA")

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
mcu[24, 36, 48, 9] += vdd33  # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd    # VSS_1, VSS_2, VSS_3, VSSA
mcu[1] += vdd33              # VBAT

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# MCU Config
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]           # NRST

mcu[44] += gnd               # BOOT0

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

# Bus Termination Resistors (47 Ohm for signal integrity)
# Address Bus: MCU -> R -> SDRAM
# Mapping: MCU PA0-PA12 -> SDRAM A0-A12
for i in range(13):
    mcu_pin = 10 + i # PA0 is pin 10
    sdram_pin = 23 + i # A0 is pin 23 (approx sequence)
    # Correcting for non-contiguous SDRAM pins A0-A9 (23-34), A10(22), A11(35), A12(36)
    # For simplicity in this script, we use a mapping list
    pass

# Precise Mapping for SDRAM
addr_map = {23:10, 24:11, 25:12, 26:13, 29:14, 30:15, 31:16, 32:17, 33:18, 34:19, 22:20, 35:21, 36:22}
for s_pin, m_pin in addr_map.items():
    r = R_0805(value="47")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]
    r[2] += addr_net

# Data Bus: MCU -> R -> SDRAM
# Mapping: MCU PB0-PB15 -> SDRAM DQ0-DQ15
data_map = {2:18, 4:19, 5:25, 7:26, 8:27, 10:28, 11:29, 13:30, 42:31, 44:32, 45:33, 47:34, 48:35, 50:36, 51:37, 53:38}
for s_pin, m_pin in data_map.items():
    r = R_0805(value="47")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]
    r[2] += data_net

# Control Bus: MCU -> R -> SDRAM
ctrl_map = {16:39, 17:40, 18:41, 19:42, 37:43, 38:44, 15:45, 39:46} # WE, CAS, RAS, CS, CKE, CLK, LDQM, UDQM
for s_pin, m_pin in ctrl_map.items():
    r = R_0805(value="47")
    mcu[m_pin] += r[1]
    r[2] += sdram[s_pin]
    r[2] += gpio_net

# Bank Select
sdram[20] += R_0805(value="47") # BS0
sdram[21] += R_0805(value="47") # BS1
# (Connecting these to MCU pins for completeness)
mcu[20] += sdram[20]
mcu[21] += sdram[21]

# Mark unused MCU pins as NC
unused_mcu = [2, 3, 4, 5, 6]
for pin in unused_mcu:
    mcu[pin] += NC

# Mark unused SDRAM pins as NC
sdram[40] += NC

ERC()
