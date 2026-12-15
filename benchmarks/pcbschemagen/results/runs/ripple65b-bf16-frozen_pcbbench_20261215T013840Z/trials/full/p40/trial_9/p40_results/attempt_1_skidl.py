from skidl import *

# ------------------------------------------------------------------
# Nets: two isolated power domains + 4 SPI signal pairs
# ------------------------------------------------------------------
vdd1   = Net("VDD1")
gnd1   = Net("GND1")
vdd2   = Net("VDD2")
gnd2   = Net("GND2")

mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")
miso_in = Net("MISO_IN")

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# ------------------------------------------------------------------
# ISO7741: 4-channel SPI digital isolator (side1 -> side2)
# ------------------------------------------------------------------
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Side 1 (logic domain)
u1[1]  += vdd1        # Vcc1
u1[2]  += mosi_in     # INA
u1[3]  += sclk_in     # INB
u1[4]  += cs_in       # INC
u1[5]  += miso_in     # IND
u1[6]  += NC          # INE (unused)
u1[7]  += NC          # INF (unused)
u1[8]  += gnd1        # GND1

# Side 2 (isolated domain)
u1[9]  += gnd2        # GND2
u1[10] += NC          # OUTF (unused)
u1[11] += NC          # OUTE (unused)
u1[12] += miso_iso    # OUTD
u1[13] += cs_iso      # OUTC
u1[14] += sclk_iso    # OUTB
u1[15] += mosi_iso    # OUTA
u1[16] += vdd2        # Vcc2

# ------------------------------------------------------------------
# Decoupling: 100nF on each side of the isolation barrier
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
