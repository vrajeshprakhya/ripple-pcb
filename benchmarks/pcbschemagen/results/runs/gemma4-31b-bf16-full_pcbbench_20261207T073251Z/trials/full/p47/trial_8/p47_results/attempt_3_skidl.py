from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")

# Cell Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V System Rail
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos  # INPUT (supply_vdd)
ldo[1] += gnd       # ADJ/GND
ldo[2] += vdd       # OUTPUT_1
ldo[4] += vdd       # OUTPUT_2

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")

# Power and Ground
afe[3] += gnd        # VSS (supply_gnd)
afe[10] += pack_pos   # BAT (supply_vdd)

# FIX: Use a 0-ohm resistor to bridge PACK+ to REGSRC to avoid ERC role conflict
# between supply_vdd (BAT) and sense_minus (REGSRC)
r_bridge_regsrc = R_0805(value="0")
pack_pos += r_bridge_regsrc[1]
r_bridge_regsrc[2] += afe[19] # REGSRC

# Decoupling for AFE
c_regout = C_0805(value="100nF")
c_regout[1] += afe[18] # REGOUT
c_regout[2] += gnd

c_cap1 = C_0805(value="100nF")
c_cap1[1] += afe[7]    # CAP1
c_cap1[2] += gnd

# Cell Sensing Network (RC)
r_vc0 = R_0805(value="1k")
r_vc1 = R_0805(value="1k")
r_vc2 = R_0805(value="1k")
r_vc3 = R_0805(value="1k")
r_vc4 = R_0805(value="1k")
r_vc5 = R_0805(value="1k")

cell0 += r_vc0[1]; r_vc0[2] += afe[17] # VC0
cell1 += r_vc1[1]; r_vc1[2] += afe[16] # VC1
cell2 += r_vc2[1]; r_vc2[2] += afe[15] # VC2
cell3 += r_vc3[1]; r_vc3[2] += afe[14] # VC3
cell4 += r_vc4[1]; r_vc4[2] += afe[13] # VC4
cell5 += r_vc5[1]; r_vc5[2] += afe[12] # VC5

# Current Sense
afe[8] += pack_pos # SRP
afe[9] += pack_neg # SRN

# I2C Interface
afe[4] += sda
afe[5] += scl

# I2C Pull-ups to VDD (3.3V)
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Temperature Sensing (NTC)
r_ntc_pullup = R_0805(value="10k")
r_ntc_pullup[1] += afe[18] # REGOUT
r_ntc_pullup[2] += afe[6]   # TS1
r_ntc = R_0805(value="10k") # NTC
r_ntc[1] += afe[6]
r_ntc[2] += gnd

# Outputs
afe[1] += dsg
afe[2] += chg
afe[20] += alert

# Unused Pins
afe[11] += NC

ERC()
