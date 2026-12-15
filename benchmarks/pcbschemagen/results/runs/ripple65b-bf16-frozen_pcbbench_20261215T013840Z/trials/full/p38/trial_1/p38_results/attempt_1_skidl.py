from skidl import *

# Define nets
VDD3V3 = Net("VDD3V3")
GND = Net("GND")
TXD = Net("TXD")
RXD = Net("RXD")
DE_RE = Net("DE_RE")
A = Net("A")
B = Net("B")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# SP3485 RS-485 transceiver
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += RXD      # RO
u1[2] += DE_RE    # ~RE
u1[3] += DE_RE    # DE
u1[4] += TXD      # DI
u1[5] += GND      # GND
u1[6] += A        # A
u1[7] += B        # B
u1[8] += VDD3V3   # VCC

# Decoupling capacitor for SP3485
c1 = C_0805(value="100nF")
c1[1] += VDD3V3
c1[2] += GND

# Termination resistor (100 ohm across A and B)
r_term = R_0805(value="100")
r_term[1] += A
r_term[2] += B

# Bus biasing resistors
r_bias1 = R_0805(value="1k")  # Pull-up on A
r_bias1[1] += A
r_bias1[2] += VDD3V3

r_bias2 = R_0805(value="1k")  # Pull-down on B
r_bias2[1] += B
r_bias2[2] += GND

# ESD protection
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += A        # D1+
u2[2] += GND      # D1-
u2[3] += GND
u2[4] += B        # D2+
u2[5] += GND      # D2-
u2[6] += NC
u2[7] += NC
u2[8] += GND
u2[9] += NC
u2[10] += NC

ERC()
