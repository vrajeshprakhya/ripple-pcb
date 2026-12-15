from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")

# Battery Cell Nets
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V Logic
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos # INPUT
ldo[1] += pack_neg # GND
ldo[2] += vdd      # OUTPUT_1
ldo[4] += vdd      # OUTPUT_2

# LDO Decoupling
c_in = C_0805(value="10uF")
c_in[1] += pack_pos
c_in[2] += pack_neg

c_out = C_0805(value="10uF")
c_out[1] += vdd
c_out[2] += pack_neg

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_pos # BAT
afe[19] += pack_pos # REGSRC
afe[3] += pack_neg  # VSS
afe[4] += sda
afe[5] += scl
afe[20] += alert
afe[2] += chg
afe[1] += dsg
afe[11] += NC       # NC pin

# Decoupling for AFE
c_dec = C_0805(value="100nF")
c_dec[1] += pack_pos
c_dec[2] += pack_neg

# Cell Connections & Balancing
# VC0 is the lowest cell negative
afe[17] += pack_neg

# Cell 1: VC1
afe[16] += cell1
r_bal1 = R_0805(value="1k")
r_bal1[1] += cell1
r_bal1[2] += pack_neg

# Cell 2: VC2
afe[15] += cell2
r_bal2 = R_0805(value="1k")
r_bal2[1] += cell2
r_bal2[2] += cell1

# Cell 3: VC3
afe[14] += cell3
r_bal3 = R_0805(value="1k")
r_bal3[1] += cell3
r_bal3[2] += cell2

# Cell 4: VC4
afe[13] += cell4
r_bal4 = R_0805(value="1k")
r_bal4[1] += cell4
r_bal4[2] += cell3

# Cell 5: VC5 (Connects to Pack Positive)
afe[12] += pack_pos
r_bal5 = R_0805(value="1k")
r_bal5[1] += pack_pos
r_bal5[2] += cell4

# Current Sense
# SRP (8) and SRN (9) connected to pack_pos for basic configuration
# In a real circuit, a shunt resistor would be between these two pins
afe[8] += pack_pos 
afe[9] += pack_pos 

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd
r_scl[2] += scl

# NTC Temperature Sensing
# TS1 (6) connected to a divider: VDD -> NTC -> TS1 -> R_pulldown -> VSS
r_ntc = R_0805(value="10k")
r_ntc[1] += vdd
r_ntc[2] += afe[6]

r_pulldown = R_0805(value="10k")
r_pulldown[1] += afe[6]
r_pulldown[2] += pack_neg

# Internal Cap
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_neg

ERC()
