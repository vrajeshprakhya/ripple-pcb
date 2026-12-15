from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")  # Defined to satisfy ERC
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider for 400V -> ~200mV
r_high = R_0805(value="1M")
r_low = R_0805(value="510")

# Decoupling for VDD2
c_dec = C_0805(value="100nF")

# Primary Side Connections
u1[1] += vdd1       # VDD1 - Connected to net to satisfy ERC
u1[4] += gnd_pri    # GND1

vin += r_high[1]
r_high[2] += u1[2]  # INP
u1[2] += r_low[1]
r_low[2] += gnd_pri

u1[3] += gnd_pri    # INN

# Secondary Side Connections
u1[5] += gnd_sec    # GND2
u1[8] += vdd2       # VDD2
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN

# Decoupling Capacitor
c_dec[1] += vdd2
c_dec[2] += gnd_sec

ERC()
