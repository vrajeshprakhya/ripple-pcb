from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")    # Primary supply net
vdd2 = Net("VDD2")    # Secondary supply net
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider for 400V -> ~200mV
# Rtop = 1M, Rbottom = 510 ohms
r_top = R_0805(value="1M")
r_bottom = R_0805(value="510")

# Decoupling for VDD2
c_dec = C_0805(value="100nF")

# Connections: Primary Side
u1[1] += vdd1         # VDD1 - Connected to satisfy ERC
u1[4] += gnd_pri      # GND1

vin += r_top[1]
r_top[2] += u1[2]     # INP
r_top[2] += r_bottom[1]
r_bottom[2] += gnd_pri
u1[3] += gnd_pri      # INN

# Connections: Secondary Side
u1[8] += vdd2         # VDD2
u1[5] += gnd_sec      # GND2
u1[7] += outp         # OUTP
u1[6] += outn         # OUTN

# Decoupling capacitor
c_dec[1] += vdd2
c_dec[2] += gnd_sec

ERC()
