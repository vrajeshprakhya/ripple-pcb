from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd_3v3 = Net("3.3V")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")
ts1_net = Net("NTC_SENSE")

# Battery Cell Nets
# CELL0 is the lowest negative terminal (PACK-)
cell0 = Net("CELL0")
cell0 += pack_neg

# CELL1 to CELL5 are the positive terminals of the 5 cells
cell_nets = [Net(f"CELL{i}") for i in range(1, 6)]

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos    # INPUT
ldo[1] += gnd          # ADJ/GND
ldo[2] += vdd_3v3      # OUTPUT_1
ldo[4] += vdd_3v3      # OUTPUT_2

# Decoupling for LDO
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_pos    # BAT
afe[19] += pack_pos    # REGSRC
afe[3] += pack_neg     # VSS
afe[18] += vdd_3v3     # REGOUT

# I2C Interface
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Control Outputs
afe[20] += alert
afe[2] += chg
afe[1] += dsg

# Temperature Sensing
afe[6] += ts1_net

# Current Sensing
afe[8] += pack_pos     # SRP
afe[9] += pack_neg     # SRN

# Internal Cap
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_neg

# Cell Sampling and Balancing Network
# VC0 is the lowest point (CELL0 / PACK-)
afe[17] += cell0

# VC1 to VC5 mapping
vc_pins = [16, 15, 14, 13, 12] # VC1, VC2, VC3, VC4, VC5
for i in range(5):
    pin_num = vc_pins[i]
    cell_net = cell_nets[i]
    
    # RC Filter for sampling
    r_filt = R_0805(value="1k")
    c_filt = C_0805(value="100nF")
    
    cell_net += r_filt[1]
    r_filt[2] += afe[pin_num]
    afe[pin_num] += c_filt[1]
    c_filt[2] += pack_neg
    
    # Balancing Resistor (connects VCn to VCn-1)
    r_bal = R_0805(value="1k")
    r_bal[1] += afe[pin_num]
    if i == 0:
        r_bal[2] += afe[17] # VC1 to VC0
    else:
        r_bal[2] += afe[vc_pins[i-1]] # VCn to VCn-1

# Decoupling for AFE logic
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += vdd_3v3
c_afe_dec[2] += gnd

# Mark unused pins
afe[11] += NC

ERC()
