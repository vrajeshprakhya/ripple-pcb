from skidl import *

# ============================================================
# 4-Channel SPI Digital Isolator using ISO7741
# 3 forward channels (MOSI, SCLK, CS) + 1 reverse channel (MISO)
# ============================================================

# ---------- Nets: Power / Ground (isolated domains) ----------
vdd1 = Net("VDD1")     # Master-side supply (3.3V)
gnd1 = Net("GND1")     # Master-side ground
vdd2 = Net("VDD2")     # Slave-side supply (3.3V)
gnd2 = Net("GND2")     # Slave-side ground

# ---------- Nets: SPI signals ----------
# Inputs (from master/slave external world)
mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")
miso_in = Net("MISO_IN")

# Outputs (isolated side)
mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# ---------- U1: Forward isolator (3 channels) ----------
# Master side -> slave side: MOSI, SCLK, CS
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd1                 # VCC1  -> master supply
u1[2]  += mosi_in              # INA   -> MOSI_IN
u1[3]  += sclk_in              # INB   -> SCLK_IN
u1[4]  += cs_in                # INC   -> CS_IN
u1[5]  += NC                   # IND   unused
u1[6]  += NC                   # INE   unused
u1[7]  += NC                   # INF   unused
u1[8]  += gnd1                 # GND1  -> master ground
u1[9]  += gnd2                 # GND2  -> slave ground
u1[10] += NC                   # OUTF  unused
u1[11] += NC                   # OUTE  unused
u1[12] += NC                   # OUTD  unused
u1[13] += cs_iso               # OUTC  -> CS_ISO
u1[14] += sclk_iso             # OUTB  -> SCLK_ISO
u1[15] += mosi_iso             # OUTA  -> MOSI_ISO
u1[16] += vdd2                 # VCC2  -> slave supply

# ---------- U2: Reverse isolator (1 channel) ----------
# Slave side -> master side: MISO
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1]  += vdd2                 # VCC1  -> slave supply
u2[2]  += miso_in              # INA   -> MISO_IN
u2[3]  += NC                   # INB   unused
u2[4]  += NC                   # INC   unused
u2[5]  += NC                   # IND   unused
u2[6]  += NC                   # INE   unused
u2[7]  += NC                   # INF   unused
u2[8]  += gnd2                 # GND1  -> slave ground
u2[9]  += gnd1                 # GND2  -> master ground
u2[10] += NC                   # OUTF  unused
u2[11] += NC                   # OUTE  unused
u2[12] += NC                   # OUTD  unused
u2[13] += NC                   # OUTC  unused
u2[14] += NC                   # OUTB  unused
u2[15] += miso_iso             # OUTA  -> MISO_ISO
u2[16] += vdd1                 # VCC2  -> master supply

# ---------- Decoupling capacitors (100nF on both sides of each IC) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# U1: master side (VDD1 - GND1)
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

# U1: slave side (VDD2 - GND2)
c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

# U2: slave side (VDD2 - GND2)
c3 = C_0805(value="100nF")
c3[1] += vdd2
c3[2] += gnd2

# U2: master side (VDD1 - GND1)
c4 = C_0805(value="100nF")
c4[1] += vdd1
c4[2] += gnd1

ERC()
