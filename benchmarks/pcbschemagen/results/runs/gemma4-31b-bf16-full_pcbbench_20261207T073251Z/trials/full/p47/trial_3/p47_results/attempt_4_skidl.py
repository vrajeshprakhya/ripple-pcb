from skidl import *

# Define Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd_3v3 = Net("3.3V")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")
vreg = Net("VREG")

# Input Cell Nodes
cell0 = Net("CELL0") # PACK-
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # PACK+

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += pack_minus
ldo[2, 4] += vdd_3v3

# Decoupling for LDO
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += pack_minus

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += pack_minus

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus    # BAT (supply_vdd)
afe[19] += pack_plus    # REGSRC (supply_vdd)
afe[3] += pack_minus     # VSS (supply_gnd)
afe[18] += vreg         # REGOUT (out)

# Decoupling for AFE REGOUT
c_reg = C_0805(value="100nF")
c_reg[1] += vreg
c_reg[2] += pack_minus

# I2C Interface
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Output signals
afe[20] += alert
afe[2] += chg
afe[1] += dsg

# Current Sense
# SRP is sense_plus, SRN is sense_minus
afe[8] += pack_plus # SRP
sense_n = Net("SENSE_N")
afe[9] += sense_n    # SRN
rsense = R_0805(value="10m")
rsense[1] += sense_n
rsense[2] += pack_minus

# Cell Sampling and Balancing Network
afe[17] += cell0 # VC0 -> PACK-

# Mapping: VC1=16, VC2=15, VC3=14, VC4=13, VC5=12
cell_map = {1: 16, 2: 15, 3: 14, 4: 13, 5: 12}
cell_nets = [cell1, cell2, cell3, cell4, cell5]
cell_negs = [cell0, cell1, cell2, cell3, cell4]

for i in range(5):
    idx = i + 1
    pin = cell_map[idx]
    pos_net = cell_nets[i]
    neg_net = cell_negs[i]
    
    # Sampling Resistor
    r_s = R_0805(value="1k")
    pos_net += r_s[1]
    afe[pin] += r_s[2]
    
    # Sampling Capacitor
    c_s = C_0805(value="100nF")
    afe[pin] += c_s[1]
    c_s[2] += neg_net
    
    # Balancing Resistor
    r_b = R_0805(value="1k")
    afe[pin] += r_b[1]
    r_b[2] += neg_net

# Temperature Sensing (NTC)
r_ntc = R_0805(value="10k") 
r_pull = R_0805(value="10k")
vreg += r_pull[1]
r_pull[2] += afe[6]
afe[6] += r_ntc[1]
r_ntc[2] += pack_minus

# Final connections
cell0 += pack_minus
cell5 += pack_plus

# Unused pins and internal caps
afe[11] += NC # NC pin
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_minus

ERC()
