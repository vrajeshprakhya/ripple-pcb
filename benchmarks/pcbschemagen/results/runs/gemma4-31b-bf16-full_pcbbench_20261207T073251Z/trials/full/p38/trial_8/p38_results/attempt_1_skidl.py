from skidl import *

# Define Nets
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
bus_a  = Net("A")
bus_b  = Net("B")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "SP3485", footprint="test:SP3485")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# SP3485 Connections
u1[8] += vdd3v3    # VCC
u1[5] += gnd       # GND
u1[1] += rxd       # RO -> RXD
u1[2] += de_re     # ~RE -> DE_RE
u1[3] += de_re     # DE -> DE_RE
u1[4] += txd       # DI -> TXD
u1[6] += bus_a     # A
u1[7] += bus_b     # B

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd3v3
c_dec[2] += gnd

# Termination Resistor (120 Ohm)
r_term = R_0805(value="120")
r_term[1] += bus_a
r_term[2] += bus_b

# Fail-safe Biasing Resistors
r_pullup = R_0805(value="4.7k")
r_pullup[1] += vdd3v3
r_pullup[2] += bus_a

r_pulldown = R_0805(value="4.7k")
r_pulldown[1] += bus_b
r_pulldown[2] += gnd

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
