from skidl import *

# Define nets
VDD3V3 = Net("VDD3V3")
GND    = Net("GND")
TXD    = Net("TXD")
RXD    = Net("RXD")
DE_RE  = Net("DE_RE")
A      = Net("A")
B      = Net("B")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# SP3485 RS-485 transceiver
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += RXD          # Receiver output
u1[2] += DE_RE        # ~RE (active low)
u1[3] += DE_RE        # DE (active high)
u1[4] += TXD          # Driver input
u1[5] += GND          # Ground
u1[6] += A            # Bus non-inverting I/O
u1[7] += B            # Bus inverting I/O
u1[8] += VDD3V3       # 3.3V supply

# Decoupling capacitor for SP3485
c1 = C_0805(value="100nF")
c1[1] += VDD3V3
c1[2] += GND

# 120 ohm termination resistor across A and B
r1 = R_0805(value="120")
r1[1] += A
r1[2] += B

# Bus biasing: 1k pull-up on A, 1k pull-down on B
r2 = R_0805(value="1k")
r2[1] += A
r2[2] += VDD3V3

r3 = R_0805(value="1k")
r3[1] += B
r3[2] += GND

# ESD protection TPD4E05U06
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += A            # D1+ protected line
u2[2] += B            # D1- protected line
u2[3] += GND          # GND
u2[8] += GND          # GND
# Unused pins marked NC
u2[4] += NC           # D2+
u2[5] += NC           # D2-
u2[6] += NC           # NC
u2[7] += NC           # NC
u2[9] += NC           # NC
u2[10] += NC          # NC

ERC()
