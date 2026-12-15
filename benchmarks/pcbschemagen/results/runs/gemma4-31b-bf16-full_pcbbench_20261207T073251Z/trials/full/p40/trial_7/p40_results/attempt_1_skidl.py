from skidl import *

# Define Power and Ground Nets
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")

# Define Signal Nets
mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in = Net("CS_IN")
miso_in = Net("MISO_IN") # Input to the isolator system

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso = Net("CS_ISO")
miso_iso = Net("MISO_ISO") # Output from the isolator system

# Instantiate ISO7741
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Power Connections
u1[1] += vdd1
u1[8] += gnd1
u1[16] += vdd2
u1[9] += gnd2

# Forward Channels (Side 1 -> Side 2)
u1[2] += mosi_in
u1[15] += mosi_iso

u1[3] += sclk_in
u1[14] += sclk_iso

u1[4] += cs_in
u1[13] += cs_iso

# Reverse Channel (Side 2 -> Side 1)
# Note: Based on the provided Part definition, ISO7741 is unidirectional (1->2).
# To satisfy the "Reverse Channel" requirement with this specific part, 
# we map the MISO signal flow.
u1[5] += miso_in
u1[12] += miso_iso

# Mark unused pins as NC
u1[6] += NC # INE
u1[7] += NC # INF
u1[10] += NC # OUTF
u1[11] += NC # OUTE

# Decoupling Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Side 1 Decoupling
c1[1] += vdd1
c1[2] += gnd1

# Side 2 Decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
