from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd_3v3 = Net("VOUT_3V3")
gnd = Net("GND") # System ground, tied to PACK-
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")

# Cell Nets
cell0 = Net("CELL0") # Same as PACK-
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Same as PACK+

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# Power Connections
u1[10] += pack_pos    # BAT
u1[19] += pack_pos    # REGSRC
u1[3] += pack_neg     # VSS
u1[18] += vdd_3v3     # REGOUT

# Decoupling for IC LDO
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_3v3
c_dec[2] += pack_neg

# Cell Sensing Connections
u1[17] += cell0       # VC0
u1[16] += cell1       # VC1
u1[15] += cell2       # VC2
u1[14] += cell3       # VC3
u1[13] += cell4       # VC4
u1[12] += cell5       # VC5

# Tie cell0 to pack_neg and cell5 to pack_pos
cell0 += pack_neg
cell5 += pack_pos

# Cell Balancing Resistors (Bleeder resistors)
# R_bal = 1k (Standard E24)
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

# Current Sensing
# Simple connection for sense pins
u1[8] += pack_pos     # SRP
u1[9] += pack_pos     # SRN (Assuming 0 ohm sense for basic schematic)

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
# TS1 connected to NTC (to GND) and Pull-up to VDD
r_ntc_pull = R_0805(value="10k")
r_ntc_pull[1] += vdd_3v3
r_ntc_pull[2] += u1[6] # TS1

# Note: The NTC itself is an external component connecting TS1 to GND
# We represent the connection to the TS1 pin.

# Control Outputs
u1[1] += dsg
u1[2] += chg
u1[20] += alert

# Unused Pins
u1[7] += C_0805(value="100nF") # CAP1 to VSS
u1[7] += pack_neg # (Wait, CAP1 is pin 7, connect to VSS)
# Correcting CAP1:
c_cap1 = C_0805(value="100nF")
u1[7] += c_cap1[1]
c_cap1[2] += pack_neg

u1[11] += NC # NC pin

ERC()
