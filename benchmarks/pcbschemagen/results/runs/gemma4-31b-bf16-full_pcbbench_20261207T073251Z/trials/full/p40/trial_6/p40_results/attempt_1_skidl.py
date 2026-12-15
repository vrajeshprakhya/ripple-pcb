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
miso_in = Net("MISO_IN") # Output of the reverse channel

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso = Net("CS_ISO")
miso_iso = Net("MISO_ISO") # Input of the reverse channel

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate ISO7741
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Power Connections
u1[1] += vdd1
u1[8] += gnd1
u1[16] += vdd2
u1[9] += gnd2

# Forward Channels (Side 1 -> Side 2)
u1[2] += mosi_in   # INA
u1[15] += mosi_iso # OUTA

u1[3] += sclk_in   # INB
u1[14] += sclk_iso # OUTB

u1[4] += cs_in     # INC
u1[13] += cs_iso   # OUTC

# Reverse Channel (Side 2 -> Side 1)
u1[7] += miso_iso  # INF (Input on Side 2)
u1[10] += miso_in   # OUTF (Output on Side 1)

# Mark unused pins as NC
u1[5] += NC   # IND
u1[6] += NC   # INE
u1[11] += NC  # OUTE
u1[12] += NC  # OUTD

# Decoupling Capacitors
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

ERC()
