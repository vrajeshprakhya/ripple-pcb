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
u1[3] += vin    # VIN
u1[1] += gnd    # GND
u1[5] += NC     # EN (floating defaults to enabled)

# Input decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# High frequency decoupling for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u1[6] # BOOT
c_boot[2] += u1[2] # SW

# Output LC filter
l1 = L_0805(value="4.7uH")
l1[1] += u1[2] # SW
l1[2] += vout

cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

# Feedback network
# Vout = Vref * (1 + R1/R2). Vref = 0.75V. 
# For 3.3V: R1=33k, R2=10k -> ~3.22V (Closest E24)
r_fb1 = R_0805(value="33k")
r_fb2 = R_0805(value="10k")

vout += r_fb1[1]
r_fb1[2] += u1[4] # FB
u1[4] += r_fb2[1]
r_fb2[2] += gnd

ERC()
