from skidl import *

# Define Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd = Net("VDD_3V3")
gnd = Net("GND")

# Cell Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Topmost cell positive is PACK+

# I2C and Control Nets
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")
chg = Net("CHG")
dsg = Net("DSG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V System Rail
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos # Input
ldo[1] += gnd       # GND
ldo[2] += vdd       # Output
ldo[4] += vdd       # Output 2

# BQ76920 AFE
u1 = Part("test", "BQ76920", footprint="test:BQ76920")
u1[3] += gnd        # VSS
u1[10] += pack_pos # BAT
u1[19] += pack_pos  # REGSRC
u1[18] += Net("VREG_OUT") # Internal LDO output
u1[4] += sda        # SDA
u1[5] += scl        # SCL
u1[1] += dsg        # DSG
u1[2] += chg        # CHG
u1[20] += alert     # ALERT
u1[11] += NC        # NC

# Current Sense
u1[8] += pack_pos   # SRP
u1[9] += Net("SENSE_NEG") # SRN

# Cell Sampling and Balancing Network
# VC0 is the lowest cell negative
u1[17] += gnd       # VC0

# VC1 to VC5
cells = [
    (u1[16], cell0),
    (u1[15], cell1),
    (u1[14], cell2),
    (u1[13], cell3),
    (u1[12], pack_pos), # VC5 is PACK+
]

for pin, net in cells:
    # RC Filter
    rf = R_0805(value="1k")
    cf = C_0805(value="100nF")
    net += rf[1]
    rf[2] += pin
    pin += cf[1]
    cf[2] += gnd
    
    # Balancing Resistor
    rb = R_0805(value="10k")
    pin += rb[1]
    rb[2] += net

# NTC Temperature Sensing
# TS1 connected to a divider: VREG_OUT -> R_NTC_PULLUP -> TS1 -> R_NTC -> GND
rn_pullup = R_0805(value="10k")
rn_ntc = R_0805(value="10k") # Representing NTC
u1[18] += rn_pullup[1]
rn_pullup[2] += u1[6]
u1[6] += rn_ntc[1]
rn_ntc[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling Capacitors
cd1 = C_0805(value="100nF")
cd1[1] += vdd
cd1[2] += gnd

cd2 = C_0805(value="100nF")
cd2[1] += u1[18] # REGOUT
cd2[2] += gnd

# Internal Cap for BQ76920
u1[7] += C_0805(value="100nF")[1] # CAP1
C_0805(value="100nF")[2] += gnd # This is a conceptual shorthand, creating a new part:
cap1 = C_0805(value="100nF")
u1[7] += cap1[1]
cap1[2] += gnd

ERC()
