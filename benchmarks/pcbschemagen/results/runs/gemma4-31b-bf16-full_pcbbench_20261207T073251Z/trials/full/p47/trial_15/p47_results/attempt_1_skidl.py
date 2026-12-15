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
gnd = Net("GND") # System ground, usually PACK-

# Mapping pack nodes
pack_p += cell5
pack_n += gnd

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC: BQ76920
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# Power and Ground
u1[10] += pack_p  # BAT
u1[19] += pack_p  # REGSRC
u1[3] += gnd      # VSS
u1[18] += vdd_3v3 # REGOUT

# Cell Sensing
u1[17] += gnd     # VC0 (Lowest cell negative)
u1[16] += cell0   # VC1
u1[15] += cell1    # VC2
u1[14] += cell2    # VC3
u1[13] += cell3    # VC4
u1[12] += cell4    # VC5

# Cell Balancing Resistors (E24 values)
# Resistors connect VC(n) to VC(n-1)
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

# Current Sensing (Direct connection for basic schematic)
u1[8] += pack_p  # SRP
u1[9] += pack_p  # SRN (Assuming 0 ohm sense or external shunt not specified)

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

# Temperature Sensing (NTC Network)
# TS1 connected to a divider: VDD_3V3 -> NTC -> TS1 -> R_fixed -> GND
r_ntc = R_0805(value="10k") # Placeholder for NTC
r_fixed = R_0805(value="10k")
r_ntc[1] += vdd_3v3
r_ntc[2] += u1[6]
r_fixed[1] += u1[6]
r_fixed[2] += gnd

# Decoupling and Stability
c_reg = C_0805(value="100nF")
c_reg[1] += vdd_3v3
c_reg[2] += gnd

c_cap1 = C_0805(value="100nF")
c_cap1[1] += u1[7]
c_cap1[2] += gnd

# Unused pins
u1[11] += NC

ERC()
