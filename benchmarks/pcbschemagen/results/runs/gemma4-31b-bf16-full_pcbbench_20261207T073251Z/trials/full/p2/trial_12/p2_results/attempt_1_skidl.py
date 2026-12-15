from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider for 400V -> ~200mV
# R_high = 1.8M (approx), R_low = 1k
r_high = R_0805(value="1.8M")
r_low = R_0805(value="1k")

# Decoupling Capacitors
c_dec1 = C_0805(value="100nF")
c_dec2 = C_0805(value="100nF")

# Connections: Input Divider
vin += r_high[1]
r_high[2] += u1[2] # INP
u1[2] += r_low[1]
r_low[2] += gnd1
u1[3] += gnd1      # INN connected to primary ground

# Connections: Power and Ground
u1[1] += vdd1      # VDD1
u1[4] += gnd1      # GND1
u1[8] += vdd2      # VDD2
u1[5] += gnd2      # GND2

# Decoupling Capacitor Connections
c_dec1[1] += vdd1
c_dec1[2] += gnd1
c_dec2[1] += vdd2
c_dec2[2] += gnd2

# Connections: Outputs
u1[7] += outp      # OUTP
u1[6] += outn      # OUTN

ERC()
