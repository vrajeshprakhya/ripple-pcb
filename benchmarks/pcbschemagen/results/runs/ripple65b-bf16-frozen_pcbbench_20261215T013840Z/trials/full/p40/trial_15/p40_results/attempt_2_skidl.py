from skidl import *

# Define nets
VDD1 = Net("VDD1")
GND1 = Net("GND1")
VDD2 = Net("VDD2")
GND2 = Net("GND2")
MOSI_IN = Net("MOSI_IN")
SCLK_IN = Net("SCLK_IN")
CS_IN = Net("CS_IN")
MISO_IN = Net("MISO_IN")
MOSI_ISO = Net("MOSI_ISO")
SCLK_ISO = Net("SCLK_ISO")
CS_ISO = Net("CS_ISO")
MISO_ISO = Net("MISO_ISO")

# Instantiate ISO7741 ICs
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u2 = Part("test", "ISO7741", footprint="test:ISO7741")

# Forward isolator U1: side1 primary, side2 secondary
u1[1] += VDD1
u1[8] += GND1
u1[16] += VDD2
u1[9] += GND2
u1[2] += MOSI_IN
u1[3] += SCLK_IN
u1[4] += CS_IN
u1[15] += MOSI_ISO
u1[14] += SCLK_ISO
u1[13] += CS_ISO
# Unused pins
u1[5] += NC
u1[6] += NC
u1[7] += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC

# Reverse isolator U2: side1 secondary, side2 primary
u2[1] += VDD2
u2[8] += GND2
u2[16] += VDD1
u2[9] += GND1
u2[2] += MISO_IN
u2[15] += MISO_ISO
# Unused pins
u2[3] += NC
u2[4] += NC
u2[5] += NC
u2[6] += NC
u2[7] += NC
u2[10] += NC
u2[11] += NC
u2[12] += NC
u2[13] += NC
u2[14] += NC

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")  # U1 VDD1-GND1
c2 = C_0805(value="100nF")  # U1 VDD2-GND2
c3 = C_0805(value="100nF")  # U2 VDD2-GND2
c4 = C_0805(value="100nF")  # U2 VDD1-GND1

c1[1] += VDD1
c1[2] += GND1
c2[1] += VDD2
c2[2] += GND2
c3[1] += VDD2
c3[2] += GND2
c4[1] += VDD1
c4[2] += GND1

ERC()
