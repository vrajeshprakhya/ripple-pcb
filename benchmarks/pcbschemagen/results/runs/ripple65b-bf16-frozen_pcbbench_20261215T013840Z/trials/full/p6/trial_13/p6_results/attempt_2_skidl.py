from skidl import *

vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Feedback divider
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")

# Inductor
l1 = L_0805(value="4.7uH")

# Input capacitors
c_in1 = C_0805(value="10uF")
c_in2 = C_0805(value="100nF")  # decoupling

# Output capacitors
c_out1 = C_0805(value="10uF")
c_out2 = C_0805(value="100nF")

# Bootstrap capacitor
c_boot = C_0805(value="100nF")

# Connections
u1[1] += gnd
u1[2] += l1[1]
u1[3] += vin
u1[4] += r1[2]
u1[5] += NC
u1[6] += c_boot[1]

# Inductor to output
l1[2] += vout

# Feedback divider
r1[1] += vout
r2[1] += u1[4]
r2[2] += gnd

# Input capacitors
c_in1[1] += vin
c_in1[2] += gnd
c_in2[1] += u1[3]
c_in2[2] += u1[1]

# Output capacitors
c_out1[1] += vout
c_out1[2] += gnd
c_out2[1] += vout
c_out2[2] += gnd

# Bootstrap capacitor
c_boot[2] += u1[2]

ERC()
