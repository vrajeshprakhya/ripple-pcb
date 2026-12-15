from skidl import *

# ---------------- Power / Ground nets ----------------
vdd1  = Net("VDD1")   # Master-side isolated supply
gnd1  = Net("GND1")   # Master-side isolated ground
vdd2  = Net("VDD2")   # Slave-side isolated supply
gnd2  = Net("GND2")   # Slave-side isolated ground

# ---------------- Input signals (master side) ----------------
mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")

# ---------------- Reverse-channel input (slave side) ----------------
miso_in = Net("MISO_IN")

# ---------------- Isolated output signals (master side) ----------------
mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# ---------------- Passive template ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# =========================================================
# U1: ISO7741 - 3 forward channels (MOSI, SCLK, CS)
#     Side 1 = master (VDD1/GND1), Side 2 = slave (VDD2/GND2)
# =========================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd1      # Vcc1 (master supply)
u1[2]  += mosi_in   # INA -> OUTA (MOSI forward)
u1[3]  += sclk_in   # INB -> OUTB (SCLK forward)
u1[4]  += cs_in     # INC -> OUTC (CS forward)
u1[5]  += NC        # IND (unused)
u1[6]  += NC        # INE (unused)
u1[7]  += NC        # INF (unused)
u1[8]  += gnd1      # GND1 (master ground)
u1[9]  += gnd2      # GND2 (slave ground)
u1[10] += NC        # OUTF (unused)
u1[11] += NC        # OUTE (unused)
u1[12] += NC        # OUTD (unused)
u1[13] += cs_iso    # OUTC (CS isolated)
u1[14] += sclk_iso  # OUTB (SCLK isolated)
u1[15] += mosi_iso  # OUTA (MOSI isolated)
u1[16] += vdd2      # Vcc2 (slave supply)

# =========================================================
# U2: ISO7741 - 1 reverse channel (MISO)
#     Side 1 = slave (VDD2/GND2), Side 2 = master (VDD1/GND1)
# =========================================================
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1]  += vdd2      # Vcc1 (slave supply)
u2[2]  += miso_in   # INA -> OUTA (MISO reverse)
u2[3]  += NC        # INB (unused)
u2[4]  += NC        # INC (unused)
u2[5]  += NC        # IND (unused)
u2[6]  += NC        # INE (unused)
u2[7]  += NC        # INF (unused)
u2[8]  += gnd2      # GND1 (slave ground)
u2[9]  += gnd1      # GND2 (master ground)
u2[10] += NC        # OUTF (unused)
u2[11] += NC        # OUTE (unused)
u2[12] += NC        # OUTD (unused)
u2[13] += NC        # OUTC (unused)
u2[14] += NC        # OUTB (unused)
u2[15] += miso_iso  # OUTA (MISO isolated to master)
u2[16] += vdd1      # Vcc2 (master supply)

# =========================================================
# Decoupling: 100nF on both sides of each isolator
# =========================================================
c1 = C_0805(value="100nF")   # U1, master side
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # U1, slave side
c2[1] += vdd2
c2[2] += gnd2

c3 = C_0805(value="100nF")   # U2, slave side
c3[1] += vdd2
c3[2] += gnd2

c4 = C_0805(value="100nF")   # U2, master side
c4[1] += vdd1
c4[2] += gnd1

ERC()
