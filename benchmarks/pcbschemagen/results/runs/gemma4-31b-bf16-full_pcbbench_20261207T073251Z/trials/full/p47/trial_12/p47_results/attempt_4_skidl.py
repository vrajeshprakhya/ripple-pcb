from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Topmost cell positive
sda = Net("SDA")
scl = Net("SCL")
vdd_3v3 = Net("VOUT_3V3")
alert_out = Net("ALERT")
chg_out = Net("CHG")
dsg_out = Net("DSG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Connect CELL5 to PACK+ to satisfy ERC (CELL5 is the top of the stack)
cell5 += pack_pos

# LDO Regulator for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos    # INPUT
ldo[1] += pack_neg    # ADJ/GND
ldo[2] += vdd_3v3     # OUTPUT_1
ldo[4] += vdd_3v3     # OUTPUT_2

# Decoupling for LDO
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += pack_neg

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += pack_neg

# AFE BQ76920
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_pos    # BAT
afe[19] += pack_pos    # REGSRC
afe[3] += pack_neg     # VSS
afe[18] += vdd_3v3     # REGOUT
afe[4] += sda           # SDA
afe[5] += scl           # SCL
afe[20] += alert_out    # ALERT
afe[2] += chg_out       # CHG
afe[1] += dsg_out       # DSG
afe[8] += pack_pos     # SRP
afe[9] += pack_pos     # SRN

# Decoupling for AFE
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += vdd_3v3
c_afe_dec[2] += pack_neg

c_cap1 = C_0805(value="100nF")
c_cap1[1] += afe[7]     # CAP1
c_cap1[2] += pack_neg

# Cell Sampling and Balancing Network
# VC0 is the lowest cell negative
afe[17] += pack_neg

# Map cells to VC pins: VC1(16), VC2(15), VC3(14), VC4(13), VC5(12)
cells = [cell0, cell1, cell2, cell3, cell4]
vc_pins = [16, 15, 14, 13, 12]

for cell_net, pin_num in zip(cells, vc_pins):
    # Sampling resistor
    r_samp = R_0805(value="1k")
    cell_net += r_samp[1]
    r_samp[2] += afe[pin_num]
    
    # Balancing resistor
    r_bal = R_0805(value="1k")
    cell_net += r_bal[1]
    r_bal[2] += afe[pin_num]

# The top of the 5th cell is PACK+ (CELL5)
r_top_samp = R_0805(value="1k")
cell5 += r_top_samp[1]
r_top_samp[2] += afe[12]

r_top_bal = R_0805(value="1k")
cell5 += r_top_bal[1]
r_top_bal[2] += afe[12]

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1]
sda += r_sda[2]
vdd_3v3 += r_scl[1]
scl += r_scl[2]

# NTC Temperature Sensing
r_ntc_pull = R_0805(value="10k")
vdd_3v3 += r_ntc_pull[1]
r_ntc_pull[2] += afe[6]

r_ntc = R_0805(value="10k") 
afe[6] += r_ntc[1]
r_ntc[2] += pack_neg

# Unused pins
afe[11] += NC

ERC()
