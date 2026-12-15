from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD")
gnd = Net("GND")

# Connect system ground to pack negative
gnd += pack_neg

# Input node names
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Connect CELL5 to PACK+ for 5-series configuration
cell5 += pack_pos

# I2C and Control Nets
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V System Rail
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos # INPUT (supply_vdd)
ldo[1] += gnd       # ADJ/GND
ldo[2] += vdd       # OUTPUT_1
ldo[4] += vdd       # OUTPUT_2

# BQ76920 AFE
u1 = Part("test", "BQ76920", footprint="test:BQ76920")
u1[3] += gnd        # VSS (supply_gnd)
u1[10] += pack_pos # BAT (supply_vdd)
u1[19] += pack_pos # REGSRC (supply_vdd)
u1[18] += Net("VREG_OUT") # REGOUT
u1[4] += sda        # SDA
u1[5] += scl        # SCL
u1[1] += dsg        # DSG
u1[2] += chg        # CHG
u1[20] += alert     # ALERT
u1[11] += NC        # NC

# Current Sense
u1[8] += pack_pos   # SRP
u1[9] += Net("SENSE_NEG") # SRN

# Cell Sampling and Balancing Network
u1[17] += gnd       # VC0

cell_mapping = [
    (u1[16], cell0),
    (u1[15], cell1),
    (u1[14], cell2),
    (u1[13], cell3),
    (u1[12], cell4),
]

for pin, net in cell_mapping:
    rf = R_0805(value="1k")
    cf = C_0805(value="100nF")
    net += rf[1]
    rf[2] += pin
    pin += cf[1]
    cf[2] += gnd
    
    rb = R_0805(value="10k")
    net += rb[1]
    rb[2] += pin

# NTC Temperature Sensing
rn_pullup = R_0805(value="10k")
rn_ntc = R_0805(value="10k")
u1[18] += rn_pullup[1]
rn_pullup[2] += u1[6]
u1[6] += rn_ntc[1]
rn_ntc[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- Decoupling Capacitors (Fixing ERC) ---
# Decoupling for LDO Input (supply_vdd)
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += pack_pos
cin_ldo[2] += gnd

# Decoupling for BQ76920 Supply (supply_vdd)
cin_u1 = C_0805(value="100nF")
cin_u1[1] += pack_pos
cin_u1[2] += gnd

# Decoupling for LDO Output (VDD)
cout_ldo = C_0805(value="100nF")
cout_ldo[1] += vdd
cout_ldo[2] += gnd

# Decoupling for BQ76920 REGOUT
cout_u1 = C_0805(value="100nF")
cout_u1[1] += u1[18]
cout_u1[2] += gnd

# Internal Cap for BQ76920
cap1 = C_0805(value="100nF")
u1[7] += cap1[1]
cap1[2] += gnd

ERC()
