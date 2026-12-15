from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Instantiate IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# IC Connections
u1[3] += vin      # VIN
u1[1] += gnd      # GND
u1[5] += NC       # EN (Floating defaults to enabled)
u1[2] += Net("SW") # SW node

# Bootstrap capacitor (SW to BOOT)
cb = C_0805(value="100nF")
cb[1] += Net("SW")
cb[2] += u1[6]    # BOOT

# Input Decoupling
cin_bulk = C_0805(value="10uF")
cin_bulk[1] += vin
cin_bulk[2] += gnd

cin_dec = C_0805(value="100nF") # Required 100nF decoupling
cin_dec[1] += vin
cin_dec[2] += gnd

# Output Filter
l1 = L_0805(value="4.7uH")
l1[1] += Net("SW")
l1[2] += vout

cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

# Feedback Network
# Vout = Vref * (1 + Rtop/Rbottom). Vref ~ 0.75V. 
# For 3.3V: Rtop=33k, Rbottom=10k -> ~3.22V (Standard E24)
r_top = R_0805(value="33k")
r_bot = R_0805(value="10k")

vout += r_top[1]
r_top[2] += u1[4] # FB
u1[4] += r_bot[1]
r_bot[2] += gnd

ERC()
