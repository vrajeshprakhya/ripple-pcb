from skidl import *

# Power and ground domains
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")

# Input signals
mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")
miso_in = Net("MISO_IN")

# Output signals
mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# Forward isolator (3 channels: MOSI, SCLK, CS)
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd1          # Vcc1
u1[2]  += mosi_in       # INA
u1[3]  += sclk_in       # INB
u1[4]  += cs_in         # INC
u1[5]  += NC            # IND
u1[6]  += NC            # INE
u1[7]  += NC            # INF
u1[8]  += gnd1          # GND1
u1[9]  += gnd2          # GND2
u1[10] += NC            # OUTF
u1[11] += NC            # OUTE
u1[12] += NC            # OUTD
u1[13] += cs_iso        # OUTC
u1[14] += sclk_iso      # OUTB
u1[15] += mosi_iso      # OUTA
u1[16] += vdd2          # Vcc2

# Reverse isolator (1 channel: MISO)
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1]  += vdd2          # Vcc1 (secondary side)
u2[2]  += miso_in       # INA
u2[3]  += NC            # INB
u2[4]  += NC            # INC
u2[5]  += NC            # IND
u2[6]  += NC            # INE
u2[7]  += NC            # INF
u2[8]  += gnd2          # GND1 (secondary side)
u2[9]  += gnd1          # GND2 (primary side)
u2[10] += NC            # OUTF
u2[11] += NC            # OUTE
u2[12] += NC            # OUTD
u2[13] += NC            # OUTC
u2[14] += NC            # OUTB
u2[15] += miso_iso      # OUTA
u2[16] += vdd1          # Vcc2 (primary side)

# Decoupling capacitors (100 nF on each Vcc-GND pair)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")

# U1 side 1 decoupling (primary)
c1[1] += vdd1
c1[2] += gnd1

# U1 side 2 decoupling (secondary)
c2[1] += vdd2
c2[2] += gnd2

# U2 side 1 decoupling (secondary)
c3[1] += vdd2
c3[2] += gnd2

# U2 side 2 decoupling (primary)
c4[1] += vdd1
c4[2] += gnd1

ERC()
