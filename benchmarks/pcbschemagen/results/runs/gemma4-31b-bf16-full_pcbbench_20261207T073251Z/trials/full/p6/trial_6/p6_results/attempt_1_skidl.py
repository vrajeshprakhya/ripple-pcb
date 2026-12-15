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

# Power and Ground
u1[3] += vin   # VIN
u1[1] += gnd   # GND

# Enable pin - connected to NC as per requirement
u1[5] += NC

# Decoupling capacitors
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# 100nF decoupling for IC VDD/VIN
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u1[2] # SW
c_boot[2] += u1[6] # BOOT

# Output filter
l1 = L_0805(value="4.7uH")
l1[1] += u1[2] # SW
l1[2] += vout

cout = C_0805(value="100uF")
cout[1] += vout
cout[2] += gnd

# Feedback network
# Vout = Vref * (1 + R1/R2). Vref = 0.75V. 
# For 3.3V: R1=33k, R2=10k (approx 3.22V)
r1 = R_0805(value="33k")
r2 = R_0805(value="10k")

vout += r1[1]
r1[2] += u1[4] # FB
u1[4] += r2[1]
r2[2] += gnd

ERC()
