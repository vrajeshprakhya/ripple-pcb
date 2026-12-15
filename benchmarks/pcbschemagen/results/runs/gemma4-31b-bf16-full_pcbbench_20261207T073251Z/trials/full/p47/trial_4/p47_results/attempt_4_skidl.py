from skidl import *

# Define Input/Output Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
sda_net = Net("SDA")
scl_net = Net("SCL")
alert_net = Net("ALERT")
chg_net = Net("CHG")
dsg_net = Net("DSG")

# Define Internal Rails
vdd = Net("VDD")
gnd = Net("GND")

# Explicitly connect PACK- to GND to resolve ERC driver/connection issues
pack_neg += gnd

# Cell Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Connect CELL0 to the common ground
cell0 += gnd

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V System Rail
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos    # INPUT
ldo[1] += gnd         # ADJ/GND
ldo[2] += vdd         # OUTPUT_1
ldo[4] += vdd         # OUTPUT_2

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[3] += gnd          # VSS (Chip ground)
afe[19] += pack_pos    # REGSRC (LDO input)
afe[18] += Net("AFE_VREG") # REGOUT
afe[10] += pack_pos    # BAT (Pack positive)
afe[8] += pack_pos     # SRP (Current sense positive)
afe[9] += Net("SENSE_N") # SRN (Current sense negative)
afe[4] += sda_net      # SDA
afe[5] += scl_net      # SCL
afe[20] += alert_net    # ALERT
afe[2] += chg_net      # CHG
afe[1] += dsg_net      # DSG

# Decoupling Capacitors
c_dec_vdd = C_0805(value="100nF")
c_dec_vdd[1] += vdd
c_dec_vdd[2] += gnd

c_dec_afe = C_0805(value="100nF")
c_dec_afe[1] += Net("AFE_VREG")
c_dec_afe[2] += gnd

c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += gnd

# Cell Sampling Network (RC Filters)
afe[17] += cell0 # VC0

cells = [cell1, cell2, cell3, cell4, cell5]
vc_pins = [16, 15, 14, 13, 12] # VC1, VC2, VC3, VC4, VC5

for i in range(5):
    r_filt = R_0805(value="1k")
    c_filt = C_0805(value="100nF")
    
    cells[i] += r_filt[1]
    r_filt[2] += afe[vc_pins[i]]
    afe[vc_pins[i]] += c_filt[1]
    c_filt[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda_net += r_sda[2]
scl_net += r_scl[2]

# NTC Temperature Sensing
r_ntc = R_0805(value="10k")
r_pull = R_0805(value="10k")
vdd += r_pull[1]
r_pull[2] += afe[6]
afe[6] += r_ntc[1]
r_ntc[2] += gnd

# Mark unused pins
afe[11] += NC

ERC()
