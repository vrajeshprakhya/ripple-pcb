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
u1[4] += Net("FB") # Feedback node

# Input Decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# IC VDD Decoupling (100nF between VIN and GND)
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

cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

# Feedback Divider
# Vout = Vfb * (1 + R1/R2). Vfb = 0.8V. 
# For 3.3V: R1=30k, R2=10k approx.
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")

vout += r1[1]
r1[2] += u1[4]     # FB
u1[4] += r2[1]
r2[2] += gnd

ERC()
