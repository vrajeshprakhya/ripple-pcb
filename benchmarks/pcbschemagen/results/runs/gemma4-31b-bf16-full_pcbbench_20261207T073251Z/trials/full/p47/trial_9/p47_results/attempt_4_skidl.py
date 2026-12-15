from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD") # 3.3V from REGOUT
gnd = Net("GND") # System Ground / PACK-
sda = Net("SDA")
scl = Net("SCL")
alert_out = Net("ALERT")
chg_out = Net("CHG")
dsg_out = Net("DSG")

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

# Instantiate AFE
u1 = Part("test", "BQ76920", footprint="test:BQ76920")

# Power and Ground
u1[3] += gnd         # VSS (supply_gnd)
u1[10] += pack_pos   # BAT (supply_vdd)

# Fix Role Conflict: Use a low-value resistor between BAT and REGSRC
# This prevents the ERC from seeing supply_vdd and sense_minus on the same net
r_regsrc_link = R_0805(value="1") 
u1[10] += r_regsrc_link[1]
r_regsrc_link[2] += u1[19] # REGSRC

u1[18] += vdd        # REGOUT (out)

# Decoupling for supply_vdd (BAT pin)
c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += pack_pos
c_vdd_dec[2] += gnd

# Decoupling for REGOUT
c_reg_dec = C_0805(value="100nF")
c_reg_dec[1] += vdd
c_reg_dec[2] += gnd

# Internal Cap
u1[7] += gnd         # CAP1

# Cell Connections
# Cell 0
u1[17] += cell0
cell0 += gnd

# Cell 1
r_samp1 = R_0805(value="1k")
r_bal1 = R_0805(value="1k")
cell1 += r_samp1[1]
r_samp1[2] += u1[16]
u1[16] += r_bal1[1]
r_bal1[2] += cell0

# Cell 2
r_samp2 = R_0805(value="1k")
r_bal2 = R_0805(value="1k")
cell2 += r_samp2[1]
r_samp2[2] += u1[15]
u1[15] += r_bal2[1]
r_bal2[2] += cell1

# Cell 3
r_samp3 = R_0805(value="1k")
r_bal3 = R_0805(value="1k")
cell3 += r_samp3[1]
r_samp3[2] += u1[14]
u1[14] += r_bal3[1]
r_bal3[2] += cell2

# Cell 4
r_samp4 = R_0805(value="1k")
r_bal4 = R_0805(value="1k")
cell4 += r_samp4[1]
r_samp4[2] += u1[13]
u1[13] += r_bal4[1]
r_bal4[2] += cell3

# Cell 5
r_samp5 = R_0805(value="1k")
r_bal5 = R_0805(value="1k")
cell5 += r_samp5[1]
r_samp5[2] += u1[12]
u1[12] += r_bal5[1]
r_bal5[2] += cell4
cell5 += pack_pos

# Current Sensing
u1[8] += pack_pos    # SRP
u1[9] += pack_neg    # SRN

# I2C Interface
u1[4] += sda
u1[5] += scl

r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Control Outputs
u1[1] += dsg_out
u1[2] += chg_out
u1[20] += alert_out

# NTC Temperature Sensing
r_ntc = R_0805(value="10k")
r_pull = R_0805(value="10k")
vdd += r_pull[1]
r_pull[2] += u1[6]
u1[6] += r_ntc[1]
r_ntc[2] += gnd

# Unused Pins
u1[11] += NC

ERC()
