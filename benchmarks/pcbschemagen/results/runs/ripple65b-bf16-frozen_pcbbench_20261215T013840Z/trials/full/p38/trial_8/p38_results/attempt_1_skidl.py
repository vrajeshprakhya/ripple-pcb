from skidl import *

# Nets
vdd3v3 = Net("VDD3V3")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
de_re = Net("DE_RE")
a = Net("A")
b = Net("B")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "SP3485", footprint="test:SP3485")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# Passives
r1 = R_0805(value="120")   # Termination resistor
r2 = R_0805(value="560")   # Pull-up on A
r3 = R_0805(value="560")   # Pull-down on B
c1 = C_0805(value="100nF") # Decoupling capacitor

# SP3485 connections
u1[1] += rxd        # RO -> RXD
u1[2] += de_re      # ~RE -> DE_RE
u1[3] += de_re      # DE -> DE_RE
u1[4] += txd        # DI <- TXD
u1[5] += gnd        # GND
u1[6] += a          # A
u1[7] += b          # B
u1[8] += vdd3v3     # VCC

# Termination
r1[1] += a
r1[2] += b

# Bus biasing
r2[1] += a
r2[2] += vdd3v3
r3[1] += b
r3[2] += gnd

# ESD protection
u2[1] += a          # D1+ -> A
u2[2] += b          # D1- -> B
u2[3] += gnd        # GND
u2[8] += gnd        # GND
# Unused pins
u2[4] += NC
u2[5] += NC
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

# Decoupling
c1[1] += vdd3v3
c1[2] += gnd

ERC()
