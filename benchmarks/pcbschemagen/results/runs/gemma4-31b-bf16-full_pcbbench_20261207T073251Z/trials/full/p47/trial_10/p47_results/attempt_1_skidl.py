from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD")
gnd = Net("GND") # System GND, tied to PACK-
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")
ntc = Net("NTC")

# Cell Nodes
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Top of 5th cell is PACK+

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos
ldo[1] += pack_neg
ldo[2] += vdd
ldo[4] += vdd

# LDO Decoupling
c_ldo_in = C_0805(value="1uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += pack_neg

c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd
c_ldo_out[2] += pack_neg

# BQ76920 AFE
u1 = Part("test", "BQ76920", footprint="test:BQ76920")
u1[3] += pack_neg # VSS
u1[10] += pack_pos # BAT
u1[19] += pack_pos # REGSRC
u1[18] += vdd # REGOUT tied to system vdd for consistency

# Decoupling for BQ76920
c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vdd
c_bq_dec[2] += pack_neg

# I2C Interface
u1[4] += sda
u1[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Output Signals
u1[20] += alert
u1[2] += chg
u1[1] += dsg

# Temperature Sensing
u1[6] += ntc

# Current Sense
u1[8] += pack_pos # SRP
u1[9] += pack_neg # SRN

# Cell Sampling and Balancing Network
# VC0 is the lowest cell negative
u1[17] += pack_neg

# Cells 1 to 5
cells = [
    (u1[16], cell0), # VC1
    (u1[15], cell1), # VC2
    (u1[14], cell2), # VC3
    (u1[13], cell3), # VC4
    (u1[12], cell4), # VC5
]

for pin, node in cells:
    # RC Filter Resistor
    r_filt = R_0805(value="1k")
    node += r_filt[1]
    pin += r_filt[2]
    
    # Balancing Resistor
    r_bal = R_0805(value="47")
    node += r_bal[1]
    pin += r_bal[2]

# Top cell positive is PACK+
# In 5S, VC5 is the positive of cell 5, which is PACK+
# However, the BQ76920 pins are defined for the cells. 
# Let's ensure the top-most sense pin is connected to the top cell.
# If we have 5 cells, VC5 is the 5th cell positive.
u1[12] += pack_pos # Connect VC5 to PACK+ for 5S configuration

# Unused pins
u1[11] += NC
u1[7] += C_0805(value="100nF")[1] # CAP1
C_0805(value="100nF")[2] += pack_neg # CAP1 to VSS

ERC()
