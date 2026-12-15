from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC instantiation
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Power and Ground connections
u1[3] += vin      # VIN
u1[1] += gnd      # GND
u1[5] += NC       # EN (floating defaults to enabled)

# Input Decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# IC Decoupling (100nF between VDD/VIN and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u1[6] # BOOT
c_boot[2] += u1[2] # SW

# Output Filter
l1 = L_0805(value="4.7uH")
l1[1] += u1[2]     # SW
l1[2] += vout      # VOUT

cout = C_0805(value="100uF")
cout[1] += vout
cout[2] += gnd

# Feedback Network
# Vout = 0.75 * (1 + Rtop/Rbot)
# For 3.3V: Rtop=33k, Rbot=10k (approx)
r_top = R_0805(value="33k")
r_bot = R_0805(value="10k")

vout += r_top[1]
r_top[2] += u1[4]  # FB
u1[4] += r_bot[1]
r_bot[2] += gnd

ERC()
