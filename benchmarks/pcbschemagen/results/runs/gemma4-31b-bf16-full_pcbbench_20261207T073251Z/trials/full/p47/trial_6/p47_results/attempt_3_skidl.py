from skidl import *

# Define Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
cell0 = Net("CELL0") # Same as pack_minus
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Same as pack_plus
sda = Net("SDA")
scl = Net("SCL")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND") # System ground = PACK-

alert_out = Net("ALERT")
chg_out = Net("CHG")
dsg_out = Net("DSG")

# Grounding
gnd += pack_minus
gnd += cell0

# Pack Plus alias
pack_plus += cell5

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V Logic
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2] += vdd_3v3
ldo[4] += vdd_3v3

# LDO Decoupling
c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += pack_plus
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd_3v3
c_out_ldo[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[3] += gnd        # VSS
afe[10] += pack_plus # BAT
afe[19] += pack_plus # REGSRC
afe[18] += vdd_3v3   # REGOUT

# BQ76920 Decoupling
c_dec_afe = C_0805(value="100nF")
c_dec_afe[1] += vdd_3v3
c_dec_afe[2] += gnd

# Cell Sampling and Balancing
# VC0 is VSS
afe[17] += gnd

# Mapping VC1-VC5 to CELL1-CELL5
cells = [cell1, cell2, cell3, cell4, cell5]
vc_pins = [16, 15, 14, 13, 12]

for pin_num, cell_net in zip(vc_pins, cells):
    # Sampling Resistor
    rs = R_0805(value="100")
    cell_net += rs[1]
    rs[2] += afe[pin_num]
    
    # Sampling Capacitor
    cs = C_0805(value="100nF")
    cs[1] += afe[pin_num]
    cs[2] += gnd
    
    # Balancing Resistor
    rb = R_0805(value="1k")
    rb[1] += afe[pin_num]
    rb[2] += cell_net

# Current Sensing
afe[8] += pack_plus # SRP
afe[9] += pack_minus # SRN

# I2C Interface
afe[4] += sda
afe[5] += scl

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd_3v3
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd_3v3
r_scl[2] += scl

# Temperature Sensing (NTC)
r_ntc_pullup = R_0805(value="10k")
r_ntc_pullup[1] += vdd_3v3
r_ntc_pullup[2] += afe[6]

r_ntc = R_0805(value="10k") 
r_ntc[1] += afe[6]
r_ntc[2] += gnd

# Outputs
afe[20] += alert_out
afe[2] += chg_out
afe[1] += dsg_out

# Internal Cap
c_cap1 = C_0805(value="100nF")
c_cap1[1] += afe[7]
c_cap1[2] += gnd

# Unused pins
afe[11] += NC

ERC()
