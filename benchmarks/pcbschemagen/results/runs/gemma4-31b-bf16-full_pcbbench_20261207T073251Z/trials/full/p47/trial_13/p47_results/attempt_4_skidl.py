from skidl import *

# Define Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")
vdd_3v3 = Net("VDD_3V3")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V Logic
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus     # INPUT
ldo[1] += pack_minus    # ADJ/GND
ldo[2] += vdd_3v3       # OUTPUT_1
ldo[4] += vdd_3v3       # OUTPUT_2

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += pack_minus
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += pack_minus

# AFE IC
u1 = Part("test", "BQ76920", footprint="test:BQ76920")
u1[10] += pack_plus     # BAT (supply_vdd)
u1[19] += pack_plus     # REGSRC (supply_vdd)
u1[3] += pack_minus     # VSS (supply_gnd)

vreg = Net("VREG")
u1[18] += vreg          # REGOUT

# Internal LDO Decoupling
c_reg = C_0805(value="100nF")
c_reg[1] += vreg
c_reg[2] += pack_minus

# Cell Connections with RC Filtering and Balancing Resistors
# Mapping: (Pin, InputNet, NegativeReferenceNet)
cell_map = [
    (u1[17], cell0, pack_minus), # VC0
    (u1[16], cell1, cell0),       # VC1
    (u1[15], cell2, cell1),       # VC2
    (u1[14], cell3, cell2),       # VC3
    (u1[13], cell4, cell3),       # VC4
    (u1[12], cell5, cell4),       # VC5
]

for pin, cell_net, cell_neg in cell_map:
    # Filter Resistor
    rf = R_0805(value="1k")
    cell_net += rf[1]
    rf[2] += pin
    # Filter Capacitor
    cf = C_0805(value="100nF")
    pin += cf[1]
    cf[2] += cell_neg
    # Balancing Resistor
    rb = R_0805(value="10k")
    pin += rb[1]
    rb[2] += cell_neg

# Current Sensing
u1[8] += pack_plus     # SRP
u1[9] += pack_minus     # SRN

# I2C Interface
u1[4] += sda
u1[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1]
vdd_3v3 += r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Outputs
u1[20] += alert
u1[2] += chg
u1[1] += dsg

# NTC Temperature Sensing
ntc_sense = Net("NTC_SENSE")
u1[6] += ntc_sense
r_ntc_pull = R_0805(value="10k")
vreg += r_ntc_pull[1]
r_ntc_pull[2] += ntc_sense

# CAP1 Capacitor
c_cap1 = C_0805(value="100nF")
u1[7] += c_cap1[1]
c_cap1[2] += pack_minus

# Unused Pins
u1[11] += NC

ERC()
