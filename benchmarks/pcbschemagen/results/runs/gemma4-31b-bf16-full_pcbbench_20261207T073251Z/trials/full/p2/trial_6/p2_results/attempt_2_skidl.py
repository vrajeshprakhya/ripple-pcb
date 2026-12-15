from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
gnd_pri = Net("GND_PRI")
vdd2 = Net("VDD2")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider for 400V -> ~188mV
r_high = R_0805(value="1M")
r_low = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# --- Primary Side Connections ---
# Input Divider
vin += r_high[1]
r_high[2] += u1[2]  # INP
u1[2] += r_low[1]
r_low[2] += gnd_pri
u1[3] += gnd_pri     # INN

# Primary Power (Connected to resolve ERC)
u1[1] += vdd1       # VDD1
u1[4] += gnd_pri    # GND1

# Primary Decoupling (Required for every IC)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# --- Secondary Side Connections ---
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN
u1[8] += vdd2       # VDD2
u1[5] += gnd_sec    # GND2

# Secondary Decoupling (Required for every IC)
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
