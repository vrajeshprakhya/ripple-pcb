from skidl import *

# Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
div = Net("DIV")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider: 400V -> ~3.3V
# R1 = 1.2M (top), R2 = 10k (bottom)
# Vdiv = 400 * 10k / (1.2M + 10k) = 3.306V
r1 = R_0805(value="1.2M")
r2 = R_0805(value="10k")

# Decoupling capacitors
c1 = C_0805(value="100nF")  # primary-side decoupling
c2 = C_0805(value="100nF")  # secondary-side decoupling

# Isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor divider connections
vin += r1[1]
r1[2] += div
r2[1] += div
r2[2] += gnd1

# AMC1350 connections
u1[1] += vdd1   # VDD1 primary supply
u1[2] += div    # INP
u1[3] += gnd1   # INN
u1[4] += gnd1   # GND1
u1[5] += gnd2   # GND2
u1[6] += outn   # OUTN
u1[7] += outp   # OUTP
u1[8] += vdd2   # VDD2 secondary supply

# Primary-side decoupling (VDD1 to GND1)
c1[1] += vdd1
c1[2] += gnd1

# Secondary-side decoupling (VDD2 to GND2)
c2[1] += vdd2
c2[2] += gnd2

ERC()
