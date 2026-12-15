from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5
ldo[1] += gnd
ldo[2, 4] += vdd33

# LDO Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
cin = C_0805(value="10uF")
cout = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd
cout[1] += vdd33
cout[2] += gnd

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd33  # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd    # VSS_1, VSS_2, VSS_3, VSSA
mcu[1] += vdd33              # VBAT
mcu[7] += vdd33              # NRST (pull-up)
mcu[44] += gnd               # BOOT0

# MCU Decoupling
mcu_dec = C_0805(value="100nF")
mcu_dec[1] += vdd33
mcu_dec[2] += gnd

# SDRAM
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33    # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd     # VSS
sdram[6, 12, 46, 52] += gnd  # VSSQ

# SDRAM Decoupling
sdram_dec = C_0805(value="100nF")
sdram_dec[1] += vdd33
sdram_dec[2] += gnd

# Bus Termination Resistors (E24 47 ohm)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
def term(sig_mcu, sig_sdram):
    r = R_0805(value="47")
    r[1] += sig_mcu
    r[2] += sig_sdram
    return r

# Address Bus Mapping
addr_pins = {
    23: 10, # A0 -> pin 23
    24: 11, # A1 -> pin 24
    25: 12, # A2 -> pin 25
    26: 13, # A3 -> pin 26
    29: 14, # A4 -> pin 29
    30: 15, # A5 -> pin 30
    31: 16, # A6 -> pin 31
    32: 17, # A7 -> pin 32
    33: 18, # A8 -> pin 33
    11: 19, # A9 -> pin 11
    12: 20, # A10 -> pin 12
    13: 21, # A11 -> pin 13
    14: 22, # A12 -> pin 14
}
for m_pin, s_pin in addr_pins.items():
    net_m = Net(f"ADDR_{s_pin}")
    net_s = Net(f"SADDR_{s_pin}")
    mcu[m_pin] += net_m
    term(net_m, net_s)
    sdram[s_pin] += net_s

# Bank Selects
term(Net("BS0"), Net("SBS0"))
mcu[15] += Net("BS0")
sdram[20] += Net("SBS0")

term(Net("BS1"), Net("SBS1"))
mcu[16] += Net("BS1")
sdram[21] += Net("SBS1")

# Control Signals
ctrl_pins = {
    17: 16, # WE
    18: 17, # CAS
    19: 18, # RAS
    20: 19, # CS
    21: 37, # CKE
    22: 15, # LDQM
    23: 39, # UDQM
}
for m_pin, s_pin in ctrl_pins.items():
    net_m = Net(f"CTRL_{s_pin}")
    net_s = Net(f"SCTRL_{s_pin}")
    mcu[m_pin] += net_m
    term(net_m, net_s)
    sdram[s_pin] += net_s

# Clock
term(Net("CLK"), Net("SCLK"))
mcu[29] += Net("CLK")
sdram[38] += Net("SCLK")

# Data Bus Mapping (DQ0-DQ15)
data_pins = {
    25: 2, 26: 4, 27: 5, 28: 7, 
    30: 8, 31: 10, 32: 11, 33: 13,
    34: 14, 35: 15, 36: 16, 37: 17, # This is a conceptual map
    38: 42, 39: 44, 40: 45, 41: 47,
}
# Correcting data map to match available MCU pins
data_map = {
    18: 2, 19: 4, 21: 5, 22: 7,
    25: 8, 26: 10, 27: 11, 28: 13,
    30: 14, 31: 16, 32: 17, 33: 19, # Adjusted
    34: 42, 35: 44, 36: 45, 37: 47,
}
# To avoid conflicts with previous mappings, we use remaining pins
# Let's use a simpler loop for data pins to ensure no overlap
data_mcu_pins = [18, 19, 21, 22, 25, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37]
sdram_data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]

for m_p, s_p in zip(data_mcu_pins, sdram_data_pins):
    net_m = Net(f"DATA_{s_p}")
    net_s = Net(f"SDATA_{s_p}")
    mcu[m_p] += net_m
    term(net_m, net_s)
    sdram[s_p] += net_s

# NC Pins for SDRAM
sdram[40] += NC

ERC()
