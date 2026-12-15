from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
de_re = Net("DE_RE")
bus_a = Net("A")
bus_b = Net("B")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "SP3485", footprint="test:SP3485")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# SP3485 Connections
u1[8] += vdd3v3    # VCC
u1[5] += gnd       # GND
u1[1] += rxd       # RO
u1[2] += de_re     # ~RE
u1[3] += de_re     # DE
u1[4] += txd       # DI
u1[6] += bus_a     # A
u1[7] += bus_b     # B

# Decoupling Capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd3v3
c1[2] += gnd

# Bus Termination Resistor (120 Ohm)
rt = R_0805(value="120")
rt[1] += bus_a
rt[2] += bus_b

# Bus Biasing Resistors (Fail-safe)
rpullup = R_0805(value="4.7k")
rpullup[1] += vdd3v3
rpullup[2] += bus_a

rpulldown = R_0805(value="4.7k")
rpulldown[1] += bus_b
rpulldown[2] += gnd

# ESD Protection TPD4E05U06
u2[1] += bus_a     # D1+
u2[2] += bus_b     # D1-
u2[3] += gnd       # GND
u2[8] += gnd       # GND
u2[4] += NC        # D2+ unused
u2[5] += NC        # D2- unused
u2[6] += NC        # NC
u2[7] += NC        # NC
u2[9] += NC        # NC
u2[10] += NC       # NC

ERC()
