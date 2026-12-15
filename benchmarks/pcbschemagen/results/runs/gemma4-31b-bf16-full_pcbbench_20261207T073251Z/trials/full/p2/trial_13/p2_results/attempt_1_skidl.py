from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary side resistor divider
# To sense 400V, we need a high ratio. 
# Using E24 values: R_high = 100k, R_low = 1k (Example scaling)
r_high = R_0805(value="100k")
r_low = R_0805(value="1k")

# Input Divider Connection
vin += r_high[1]
r_high[2] += u1[2]  # INP
u1[3] += r_low[1]   # INN
r_low[2] += gnd_pri

# AMC1350 Primary Side Power (Assumed provided externally)
# u1[1] (VDD1) and u1[4] (GND1) are left unconnected as per instructions
u1[1] += NC
u1[4] += NC

# AMC1350 Secondary Side Power and Ground
u1[8] += vdd2
u1[5] += gnd_sec

# Decoupling Capacitor for VDD2
c_dec = C_0805(value="100nF")
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Differential Outputs
u1[7] += outp
u1[6] += outn

ERC()
