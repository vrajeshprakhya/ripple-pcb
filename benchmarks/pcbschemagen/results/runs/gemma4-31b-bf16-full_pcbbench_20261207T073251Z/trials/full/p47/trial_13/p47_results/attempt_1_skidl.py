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
gnd = Net("GND") # System ground / PACK-

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V Logic
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2] += vdd_3v3
ldo[4] += vdd_3v3 # Parallel output pins

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# AFE IC
u1 = Part("test", "BQ76920", footprint="test:BQ76920")
u1[10] += pack_plus  # BAT
u1[3] += pack_minus  # VSS
u1[19] += pack_plus  # REGSRC
u1[18] += Net("VREG") # REGOUT (Internal LDO)

# Internal LDO Decoupling
c_reg = C_0805(value="100nF")
c_reg[1] += Net("VREG")
c_reg[2] += pack_minus

# Cell Connections with RC Filtering and Balancing Resistors
# Cells: VC0(CELL0), VC1(CELL1)... VC5(CELL5)
cells = [
    (u1[17], cell0, pack_minus), # VC0
    (u1[16], cell1, cell0),       # VC1
    (u1[15], cell2, cell1),       # VC2
    (u1[14], cell3, cell2),       # VC3
    (u1[13], cell4, cell3),       # VC4
    (u1[12], cell5, cell4),       # VC5
]

for pin, cell_net, cell_neg in cells:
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
u1[8] += pack_plus   # SRP
u1[9] += pack_minus  # SRN (Assuming shunt is between PACK- and VSS)

# I2C Interface
u1[4] += sda
u1[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Outputs
u1[20] += alert
u1[2] += chg
u1[1] += dsg

# NTC Temperature Sensing
u1[6] += Net("NTC_SENSE")
r_ntc_pull = R_0805(value="10k")
Net("VREG") += r_ntc_pull[1]
r_ntc_pull[2] += Net("NTC_SENSE")
# NTC resistor would go from NTC_SENSE to VSS (External component)

# Unused Pins
u1[7] += C_0805(value="100nF") # CAP1
u1[7] += pack_minus # Capacitor to VSS
u1[11] += NC

ERC()
