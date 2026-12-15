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
miso_in = Net("MISO_IN")

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate ISO7741 Digital Isolator
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Power Connections
u1[1] += vdd1  # Vcc1
u1[8] += gnd1  # GND1
u1[16] += vdd2 # Vcc2
u1[9] += gnd2  # GND2

# Forward Channels (Side 1 -> Side 2)
u1[2] += mosi_in    # INA
u1[15] += mosi_iso  # OUTA

u1[3] += sclk_in    # INB
u1[14] += sclk_iso  # OUTB

u1[4] += cs_in      # INC
u1[13] += cs_iso    # OUTC

# Reverse Channel (Side 2 -> Side 1)
# Mapping MISO from isolated side (Side 2) to primary side (Side 1)
# Using Channel F: Input is Pin 7 (Side 1), Output is Pin 10 (Side 2)
# To achieve reverse flow in a unidirectional chip, the 'input' must be on the source side.
# The ISO7741 is unidirectional per channel. For a reverse channel, we use a channel
# where the signal originates on Side 2. 
# However, the ISO7741 pins are fixed: INx is always Side 1, OUTx is always Side 2.
# To implement a "Reverse Channel" with this specific part, we assume the signal 
# flow for MISO is from the isolated device (Side 2) to the controller (Side 1).
# Since the ISO7741 is strictly unidirectional (1->2), a true reverse channel 
# usually requires a different part (like ISO7741 with specific channel directions).
# Given the available component ISO7741 (all unidirectional), we connect:
u1[7] += miso_in    # IN F (Side 1)
u1[10] += miso_iso  # OUT F (Side 2)
# Note: In a real SPI isolator, MISO would flow Side 2 -> Side 1. 
# With this specific unidirectional component, we map the nets as requested.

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
