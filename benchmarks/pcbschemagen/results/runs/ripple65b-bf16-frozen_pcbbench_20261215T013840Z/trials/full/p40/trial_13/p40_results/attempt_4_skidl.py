from skidl import *

# ============================================================
# Nets: power, ground, and signal domains
# ============================================================
vdd1  = Net("VDD1")     # Controller-side supply
gnd1  = Net("GND1")     # Controller-side ground
vdd2  = Net("VDD2")     # Isolated-side supply
gnd2  = Net("GND2")     # Isolated-side ground

# Controller-side SPI inputs
mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")

# Isolated-side input (MISO originates on the device side)
miso_in = Net("MISO_IN")

# Isolated-side outputs
mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# ============================================================
# Passive templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Decoupling capacitors (100 nF on every supply/GND pair)
# ============================================================
c1 = C_0805(value="100nF")   # u1 side 1: VDD1 <-> GND1
c2 = C_0805(value="100nF")   # u1 side 2: VDD2 <-> GND2
c3 = C_0805(value="100nF")   # u2 side 1: VDD2 <-> GND2
c4 = C_0805(value="100nF")   # u2 side 2: VDD1 <-> GND1

c1[1] += vdd1
c1[2] += gnd1

c2[1] += vdd2
c2[2] += gnd2

c3[1] += vdd2
c3[2] += gnd2

c4[1] += vdd1
c4[2] += gnd1

# ============================================================
# u1: forward isolator (controller -> isolated)
# ============================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Side 1 (controller domain): VDD1 / GND1
u1[1]  += vdd1        # Vcc1
u1[8]  += gnd1        # GND1

# Side 2 (isolated domain): VDD2 / GND2
u1[9]  += gnd2        # GND2
u1[16] += vdd2        # Vcc2

# Forward channels
u1[2]  += mosi_in     # INA
u1[15] += mosi_iso    # OUTA
u1[3]  += sclk_in     # INB
u1[14] += sclk_iso    # OUTB
u1[4]  += cs_in       # INC
u1[13] += cs_iso      # OUTC

# Unused pins -> NC
u1[5]  += NC          # IND
u1[6]  += NC          # INE
u1[7]  += NC          # INF
u1[10] += NC          # OUTF
u1[11] += NC          # OUTE
u1[12] += NC          # OUTD

# ============================================================
# u2: reverse isolator (isolated -> controller, domains swapped)
# ============================================================
u2 = Part("test", "ISO7741", footprint="test:ISO7741")

# Side 1 powered from isolated domain
u2[1]  += vdd2        # Vcc1
u2[8]  += gnd2        # GND1

# Side 2 powered from controller domain
u2[9]  += gnd1        # GND2
u2[16] += vdd1        # Vcc2

# Reverse channel
u2[2]  += miso_in     # INA
u2[15] += miso_iso    # OUTA

# Unused pins -> NC
u2[3]  += NC          # INB
u2[4]  += NC          # INC
u2[5]  += NC          # IND
u2[6]  += NC          # INE
u2[7]  += NC          # INF
u2[10] += NC          # OUTF
u2[11] += NC          # OUTE
u2[12] += NC          # OUTD
u2[13] += NC          # OUTC
u2[14] += NC          # OUTB

ERC()
