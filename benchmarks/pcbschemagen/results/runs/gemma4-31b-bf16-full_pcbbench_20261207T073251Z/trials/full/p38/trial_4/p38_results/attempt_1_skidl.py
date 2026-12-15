from skidl import *

# Define nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
de_re = Net("DE_RE")
bus_a = Net("A")
bus_b = Net("B")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Transceiver
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[8] += vdd3v3    # VCC
u1[5] += gnd       # GND
u1[1] += rxd       # RO
u1[2] += de_re     # ~RE
u1[3] += de_re     # DE
u1[4] += txd       # DI
u1[6] += bus_a     # A
u1[7] += bus_b     # B

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd3v3
c_dec[2] += gnd

# Termination resistor (120 Ohm)
r_term = R_0805(value="120")
r_term[1] += bus_a
r_term[2] += bus_b

# Bus Biasing (Fail-safe)
r_pullup = R_0805(value="4.7k")
r_pullup[1] += vdd3v3
r_pullup[2] += bus_a

r_pulldown = R_0805(value="4.7k")
r_pulldown[1] += bus_b
r_pulldown[2] += gnd

# ESD Protection
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[1] += bus_a      # D1+
u_esd[2] += bus_b      # D1-
u_esd[3] += gnd        # GND
u_esd[4] += NC         # D2+
u_esd[5] += NC         # D2-
u_esd[6] += NC         # NC
u_esd[7] += NC         # NC
u_esd[8] += gnd        # GND
u_esd[9] += NC         # NC
u_esd[10] += NC        # NC

ERC()
