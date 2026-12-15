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

# Forward isolator u1 (3 channels: MOSI, SCLK, CS)
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1] += VDD1      # Vcc1
u1[2] += MOSI_IN   # INA
u1[3] += SCLK_IN   # INB
u1[4] += CS_IN     # INC
u1[5] += NC        # IND
u1[6] += NC        # INE
u1[7] += NC        # INF
u1[8] += GND1      # GND1
u1[9] += GND2      # GND2
u1[10] += NC       # OUTF
u1[11] += NC       # OUTE
u1[12] += NC       # OUTD
u1[13] += CS_ISO   # OUTC
u1[14] += SCLK_ISO # OUTB
u1[15] += MOSI_ISO # OUTA
u1[16] += VDD2     # Vcc2

# Reverse isolator u2 (1 channel: MISO)
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1] += VDD2      # Vcc1 (secondary side power)
u2[2] += MISO_IN   # INA
u2[3] += NC        # INB
u2[4] += NC        # INC
u2[5] += NC        # IND
u2[6] += NC        # INE
u2[7] += NC        # INF
u2[8] += GND2      # GND1 (secondary side ground)
u2[9] += GND1      # GND2 (primary side ground)
u2[10] += NC       # OUTF
u2[11] += NC       # OUTE
u2[12] += NC       # OUTD
u2[13] += NC       # OUTC
u2[14] += NC       # OUTB
u2[15] += MISO_ISO # OUTA
u2[16] += VDD1     # Vcc2 (primary side power)

# Decoupling capacitors (100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += VDD1
c1[2] += GND1

c2 = C_0805(value="100nF")
c2[1] += VDD2
c2[2] += GND2

ERC()
