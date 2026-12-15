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
u1[5] += NC       # EN (Floating defaults to enabled)

# Bootstrap capacitor (SW to BOOT)
c_boot = C_0805(value="100nF")
u1[2] += c_boot[1] # SW
c_boot[2] += u1[6] # BOOT

# Power Stage: Inductor and Output Capacitor
l1 = L_0805(value="4.7uH")
u1[2] += l1[1]     # SW to Inductor
l1[2] += vout      # Inductor to VOUT

c_out = C_0805(value="10uF")
vout += c_out[1]
c_out[2] += gnd

# Input Capacitor and Decoupling
c_in = C_0805(value="10uF")
vin += c_in[1]
c_in[2] += gnd

c_dec = C_0805(value="100nF")
vin += c_dec[1]
c_dec[2] += gnd

# Feedback Network
# Vout = Vref * (1 + R1/R2). For Vref=0.75V, R1=33k, R2=10k -> ~3.22V
rfb1 = R_0805(value="33k")
rfb2 = R_0805(value="10k")

vout += rfb1[1]
rfb1[2] += u1[4]   # FB pin
u1[4] += rfb2[1]
rfb2[2] += gnd

ERC()
