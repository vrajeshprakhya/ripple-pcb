from skidl import *

# Define Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # PACK+
pack_p = Net("PACK+")
pack_n = Net("PACK-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Mapping pack nodes
pack_p += cell5
pack_n += gnd

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC: BQ76920
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# Power and Ground
u1[10] += pack_p  # BAT (supply_vdd)
u1[3] += gnd      # VSS (supply_gnd)
u1[18] += vdd_3v3 # REGOUT (out)

# Fix Topology Conflict: REGSRC (pin 19) has 'sense_minus' role in metadata.
# We use a 0R resistor to isolate the net from the 'supply_vdd' role of BAT.
regsrc_net = Net("REGSRC_NET")
r_iso = R_0805(value="0")
r_iso[1] += pack_p
r_iso[2] += regsrc_net
u1[19] += regsrc_net

# Decoupling for supply_vdd (BAT)
c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += pack_p
c_vdd_dec[2] += gnd

# Cell Sensing
u1[17] += gnd     # VC0
u1[16] += cell0   # VC1
u1[15] += cell1    # VC2
u1[14] += cell2    # VC3
u1[13] += cell3    # VC4
u1[12] += cell4    # VC5

# Cell Balancing Resistors
rb0 = R_0805(value="1k")
rb0[1] += cell0
rb0[2] += gnd

rb1 = R_0805(value="1k")
rb1[1] += cell1
rb1[2] += cell0

rb2 = R_0805(value="1k")
rb2[1] += cell2
rb2[2] += cell1

rb3 = R_0805(value="1k")
rb3[1] += cell3
rb3[2] += cell2

rb4 = R_0805(value="1k")
rb4[1] += cell4
rb4[2] += cell3

# Current Sensing
rsense_net = Net("RSENSE_NET")
r_sense = R_0805(value="10m")
r_sense[1] += pack_p
r_sense[2] += rsense_net

u1[8] += pack_p      # SRP (sense_plus)
u1[9] += rsense_net  # SRN (sense_minus)

# I2C Interface
u1[4] += sda
u1[5] += scl

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd_3v3
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd_3v3
r_scl[2] += scl

# Control and Alert
u1[20] += alert
u1[2] += chg
u1[1] += dsg

# Temperature Sensing
r_ntc = R_0805(value="10k")
r_fixed = R_0805(value="10k")
r_ntc[1] += vdd_3v3
r_ntc[2] += u1[6]
r_fixed[1] += u1[6]
r_fixed[2] += gnd

# Decoupling for REGOUT
c_reg = C_0805(value="100nF")
c_reg[1] += vdd_3v3
c_reg[2] += gnd

# Stability capacitor for CAP1
c_cap1 = C_0805(value="100nF")
c_cap1[1] += u1[7]
c_cap1[2] += gnd

# Unused pins
u1[11] += NC

ERC()
