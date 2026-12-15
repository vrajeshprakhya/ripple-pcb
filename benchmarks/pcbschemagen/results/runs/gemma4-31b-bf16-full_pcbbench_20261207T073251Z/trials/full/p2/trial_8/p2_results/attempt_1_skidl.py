from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1") # Primary supply (external)
gnd_pri = Net("GND_PRI")
vdd2 = Net("VDD2") # Secondary supply
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider to scale 400V down
# Using 100k and 1k for demonstration of connectivity 
# (In practice, higher values are used for 400V)
r_high = R_0805(value="100k")
r_low = R_0805(value="1k")

# Decoupling capacitors
c_dec1 = C_0805(value="100nF")
c_dec2 = C_0805(value="100nF")

# Primary Side Connections
vin += r_high[1]
r_high[2] += u1[2] # INP
u1[2] += r_low[1]
r_low[2] += gnd_pri
u1[3] += gnd_pri    # INN connected to primary ground
u1[1] += vdd1       # VDD1
u1[4] += gnd_pri    # GND1

# Primary Decoupling
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Secondary Side Connections
u1[8] += vdd2       # VDD2
u1[5] += gnd_sec    # GND2
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN

# Secondary Decoupling
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
