from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
gnd = Net("GND")
vdd_3v3 = Net("VOUT_3V3")
srn_net = Net("SRN_NET") # Separate net for sense-minus to avoid role conflict

# Tie GND to PACK-
pack_neg += gnd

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

# Tie cell boundaries
cell0 += pack_neg
cell5 += pack_pos

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# Power Connections
u1[10] += pack_pos    # BAT (supply_vdd)
u1[19] += pack_pos    # REGSRC (supply_vdd)
u1[3] += pack_neg     # VSS (supply_gnd)
u1[18] += vdd_3v3     # REGOUT (out)

# Decoupling for supply_vdd (PACK+)
c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += pack_pos
c_vdd_dec[2] += pack_neg

# Decoupling for REGOUT
c_reg_dec = C_0805(value="100nF")
c_reg_dec[1] += vdd_3v3
c_reg_dec[2] += pack_neg

# Cell Sensing Connections
u1[17] += cell0       # VC0
u1[16] += cell1       # VC1
u1[15] += cell2       # VC2
u1[14] += cell3       # VC3
u1[13] += cell4       # VC4
u1[12] += cell5       # VC5

# Cell Balancing Resistors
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

rb5 = R_0805(value="1k")
rb5[1] += cell5
rb5[2] += cell4

# Current Sensing - Fix Topology Conflict
# SRP is connected to PACK+, SRN is connected via a sense resistor
u1[8] += pack_pos     # SRP (sense_plus)
r_sense = R_0805(value="10m") # Small sense resistor
r_sense[1] += pack_pos
r_sense[2] += srn_net
u1[9] += srn_net      # SRN (sense_minus)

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

# NTC Temperature Sensing
r_ntc_pull = R_0805(value="10k")
r_ntc_pull[1] += vdd_3v3
r_ntc_pull[2] += u1[6] # TS1

# Control Outputs
u1[1] += dsg
u1[2] += chg
u1[20] += alert

# Internal Capacitor
c_cap1 = C_0805(value="100nF")
u1[7] += c_cap1[1]
c_cap1[2] += pack_neg

# Unused Pins
u1[11] += NC

ERC()
