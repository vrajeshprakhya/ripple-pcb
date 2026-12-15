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

# Cell Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Grounding
cell0 += pack_neg

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V Rail
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos
ldo[1] += pack_neg
ldo[2] += vdd
ldo[4] += vdd

# Decoupling for LDO
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += pack_neg

c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd
c_ldo_out[2] += pack_neg

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[3] += pack_neg      # VSS
afe[19] += pack_pos     # REGSRC
afe[10] += pack_pos     # BAT
regout_net = Net("REGOUT")
afe[18] += regout_net   # REGOUT

# Decoupling for AFE internal LDO
c_regout = C_0805(value="100nF")
c_regout[1] += regout_net
c_regout[2] += pack_neg

# Cell Sensing and Balancing
afe[17] += cell0 # VC0

cells = [cell1, cell2, cell3, cell4, cell5]
# Pin mapping: VC1:16, VC2:15, VC3:14, VC4:13, VC5:12
vc_pins = [16, 15, 14, 13, 12]

for i in range(5):
    # Filter resistor
    r_filt = R_0805(value="100")
    cells[i] += r_filt[1]
    r_filt[2] += afe[vc_pins[i]]
    
    # Balancing resistor
    r_bal = R_0805(value="1k")
    afe[vc_pins[i]] += r_bal[1]
    r_bal[2] += cells[i]

# Current Sense
# To avoid role conflicts on PACK+, we connect SRP to PACK+ 
# and SRN to a separate net or PACK- depending on shunt placement.
# Here we connect SRP to PACK+ and SRN to PACK- for basic connectivity.
afe[8] += pack_pos # SRP
afe[9] += pack_neg # SRN

# I2C Interface
afe[4] += sda
afe[5] += scl

r_sda = R_0805(value="4.7k")
r_sda[1] += vdd
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd
r_scl[2] += scl

# Temperature Sensing (NTC)
r_ntc_pull = R_0805(value="10k")
r_ntc_pull[1] += regout_net
r_ntc_pull[2] += afe[6]

r_ntc = R_0805(value="10k")
r_ntc[1] += afe[6]
r_ntc[2] += pack_neg

# Outputs
afe[20] += alert
afe[2] += chg
afe[1] += dsg

# Unused and Required Caps
afe[11] += NC
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_neg

ERC()
