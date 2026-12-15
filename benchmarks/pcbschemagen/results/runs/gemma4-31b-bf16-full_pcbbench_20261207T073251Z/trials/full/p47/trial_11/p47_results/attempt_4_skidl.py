from skidl import *

# Define Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd = Net("VDD") # 3.3V
gnd = Net("GND")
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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Grounding: CELL0 is the reference ground
gnd += cell0

# LDO for 3.3V System Power
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus # INPUT (supply_vdd)
ldo[1] += gnd       # ADJ/GND (supply_gnd)
ldo[2] += vdd       # OUTPUT_1
ldo[4] += vdd       # OUTPUT_2

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus  # BAT (supply_vdd)
afe[3] += gnd         # VSS (supply_gnd)
afe[18] += vdd        # REGOUT
afe[4] += sda         # SDA
afe[5] += scl         # SCL
afe[20] += alert      # ALERT
afe[2] += chg         # CHG
afe[1] += dsg         # DSG

# Fix for Role Conflict on REGSRC (Pin 19)
# We use a resistor to break the direct net role connection between supply_vdd and sense_minus
r_regsrc = R_0805(value="1k")
pack_plus += r_regsrc[1]
r_regsrc[2] += afe[19]

# Decoupling for LDO Input (supply_vdd)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd

# Decoupling for BQ76920 Supply (supply_vdd)
c_afe_vdd = C_0805(value="100nF")
c_afe_vdd[1] += pack_plus
c_afe_vdd[2] += gnd

# Decoupling for 3.3V rail
c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += vdd
c_vdd_dec[2] += gnd

# Cell Sensing Network (RC)
afe[17] += cell0 # VC0

cells = [cell1, cell2, cell3, cell4, cell5]
vc_pins = [16, 15, 14, 13, 12]

for cell_net, pin_num in zip(cells, vc_pins):
    r_sense = R_0805(value="1k")
    cell_net += r_sense[1]
    r_sense[2] += afe[pin_num]
    
    # Balancing resistor
    r_bal = R_0805(value="1k")
    cell_net += r_bal[1]
    r_bal[2] += afe[pin_num]

# Current Sense
afe[8] += pack_plus   # SRP
afe[9] += pack_minus  # SRN

# Temperature Sensing (NTC)
r_ntc_pullup = R_0805(value="10k")
vdd += r_ntc_pullup[1]
r_ntc_pullup[2] += afe[6] # TS1

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1]
sda += r_sda[2]
vdd += r_scl[1]
scl += r_scl[2]

# BQ76920 Internal Cap
c_cap1 = C_0805(value="100nF")
c_cap1[1] += afe[7] # CAP1
c_cap1[2] += gnd

# Unused pins
afe[11] += NC

ERC()
