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
cell0 = Net("CELL0") # Same as PACK-
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Same as PACK+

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
afe[18] += Net("REGOUT") # Internal LDO output

# Decoupling for AFE internal LDO
c_regout = C_0805(value="100nF")
c_regout[1] += Net("REGOUT")
c_regout[2] += pack_neg

# Cell Sensing and Balancing
# VC0 is ground
afe[17] += cell0

# VC1 to VC5
cells = [cell1, cell2, cell3, cell4, cell5]
for i in range(1, 6):
    pin_num = 16 - (i-1) # VC1=16, VC2=15, VC3=14, VC4=13, VC5=12
    # Filter resistor
    r_filt = R_0805(value="100")
    cells[i-1] += r_filt[1]
    r_filt[2] += afe[pin_num]
    
    # Balancing resistor (connected from pin to cell)
    r_bal = R_0805(value="1k")
    afe[pin_num] += r_bal[1]
    r_bal[2] += cells[i-1]

# Current Sense
afe[8] += pack_pos # SRP
afe[9] += pack_pos # SRN (Simplified for schematic)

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
# Pull up from REGOUT to TS1, then NTC from TS1 to GND
r_ntc_pull = R_0805(value="10k")
r_ntc_pull[1] += Net("REGOUT")
r_ntc_pull[2] += afe[6]

r_ntc = R_0805(value="10k") # Representing NTC
r_ntc[1] += afe[6]
r_ntc[2] += pack_neg

# Outputs
afe[20] += alert
afe[2] += chg
afe[1] += dsg

# Unused pins
afe[11] += NC
afe[7] += C_0805(value="100nF") # CAP1 to VSS
# The capacitor above connects pin 7 to pack_neg implicitly if we define it:
# Let's be explicit:
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_neg

ERC()
