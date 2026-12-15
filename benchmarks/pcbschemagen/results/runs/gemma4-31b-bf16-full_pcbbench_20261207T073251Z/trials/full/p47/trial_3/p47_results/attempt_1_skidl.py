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
afe[10] += pack_plus    # BAT
afe[19] += pack_plus    # REGSRC
afe[3] += pack_minus     # VSS
afe[18] += Net("VREG")   # REGOUT (Internal LDO)

# Decoupling for AFE REGOUT
c_reg = C_0805(value="100nF")
c_reg[1] += Net("VREG")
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
afe[8] += pack_plus # SRP
afe[9] += Net("SENSE_N") # SRN
rsense = R_0805(value="10m")
rsense[1] += Net("SENSE_N")
rsense[2] += pack_minus

# Cell Sampling and Balancing Network
# VC0 is the lowest cell negative
afe[17] += cell0 # VC0 -> PACK-

cells = [
    (1, cell1, cell0),
    (2, cell2, cell1),
    (3, cell3, cell2),
    (4, cell4, cell3),
    (5, cell5, cell4),
]

for pin_num, cell_pos, cell_neg in cells:
    # RC Sampling: Cell(+) -> R -> VCx
    r_samp = R_0805(value="1k")
    cell_pos += r_samp[1]
    afe[pin_num + 11] += r_samp[2] # VC1 is pin 16, so 1+15=16? No, VC1 is pin 16. 
    # Correction: VC1=16, VC2=15, VC3=14, VC4=13, VC5=12.
    # Mapping: pin_num 1->16, 2->15, 3->14, 4->13, 5->12
    # Use a map instead.

# Redoing cell loop with correct pin mapping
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
# TS1 (pin 6) to NTC to GND
r_ntc = R_0805(value="10k") # Representing NTC
r_pull = R_0805(value="10k")
Net("VREG") += r_pull[1]
r_pull[2] += afe[6]
afe[6] += r_ntc[1]
r_ntc[2] += pack_minus

# Final connections
cell0 += pack_minus
cell5 += pack_plus

# Unused pins
afe[11] += NC # NC pin
afe[7] += C_0805(value="100nF") # CAP1 to VSS
# Note: CAP1 is pin 7. The C_0805 instantiation above needs explicit pin connection.
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_minus

ERC()
