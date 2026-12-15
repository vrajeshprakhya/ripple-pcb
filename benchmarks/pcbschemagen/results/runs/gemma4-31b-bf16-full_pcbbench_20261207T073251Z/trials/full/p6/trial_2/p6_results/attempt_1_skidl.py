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

# IC Connections
u1[3] += vin      # VIN
u1[1] += gnd      # GND
u1[5] += NC       # EN (floating defaults to enabled)
u1[4] += Net("FB") # FB

# Decoupling capacitor for IC (100nF between VIN and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Input filter capacitor
c_in = C_0805(value="10uF")
c_in[1] += vin
c_in[2] += gnd

# Bootstrap capacitor (between SW and BOOT)
c_boot = C_0805(value="100nF")
c_boot[1] += u1[2] # SW
c_boot[2] += u1[6] # BOOT

# Power Inductor (between SW and VOUT)
l1 = L_0805(value="4.7uH")
l1[1] += u1[2]     # SW
l1[2] += vout      # VOUT

# Output filter capacitor
c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd

# Feedback divider to set VOUT = 3.3V
# Vout = Vref * (1 + R1/R2). Assuming Vref = 0.75V
# R1 = 33k, R2 = 10k -> Vout = 0.75 * (1 + 3.3) = 3.225V
r1 = R_0805(value="33k")
r2 = R_0805(value="10k")

vout += r1[1]
r1[2] += u1[4] # FB
u1[4] += r2[1]
r2[2] += gnd

ERC()
