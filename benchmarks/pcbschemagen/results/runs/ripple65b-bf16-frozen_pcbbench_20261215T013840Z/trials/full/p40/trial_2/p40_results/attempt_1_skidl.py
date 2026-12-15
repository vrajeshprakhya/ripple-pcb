from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd1    = Net("VDD1")
gnd1    = Net("GND1")
vdd2    = Net("VDD2")
gnd2    = Net("GND2")

mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")
miso_in = Net("MISO_IN")

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Isolator: ISO7741
# ------------------------------------------------------------------
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Power connections
u1[1]  += vdd1      # Vcc1
u1[8]  += gnd1      # GND1
u1[16] += vdd2      # Vcc2
u1[9]  += gnd2      # GND2

# Forward channels (3)
u1[2]  += mosi_in    # INA
u1[15] += mosi_iso   # OUTA
u1[3]  += sclk_in    # INB
u1[14] += sclk_iso   # OUTB
u1[4]  += cs_in      # INC
u1[13] += cs_iso     # OUTC

# Reverse channel (1) – logically reverse in SPI, physically forward
u1[5]  += miso_in    # IND
u1[12] += miso_iso   # OUTD

# Unused pins
u1[6]  += NC         # INE
u1[7]  += NC         # INF
u1[10] += NC         # OUTF
u1[11] += NC         # OUTE

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF on each side)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

# ------------------------------------------------------------------
# ERC check
# ------------------------------------------------------------------
ERC()
