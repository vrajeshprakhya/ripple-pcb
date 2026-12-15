from skidl import *

# ---------- Nets ----------
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
a      = Net("A")
b      = Net("B")

# ---------- IC: SP3485 RS-485 transceiver ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd          # RO -> RXD
u1[2] += de_re        # ~RE tied to DE_RE
u1[3] += de_re        # DE  tied to DE_RE
u1[4] += txd          # DI  <- TXD
u1[5] += gnd          # GND
u1[6] += a            # A bus line
u1[7] += b            # B bus line
u1[8] += vdd3v3       # VCC

# ---------- Decoupling capacitor (100nF) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd3v3
c1[2] += gnd

# ---------- Resistors ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# 120 ohm termination across A and B
r_term = R_0805(value="120")
r_term[1] += a
r_term[2] += b

# Bus bias: A pulled up to VDD3V3
r_bias_a = R_0805(value="560")
r_bias_a[1] += a
r_bias_a[2] += vdd3v3

# Bus bias: B pulled down to GND
r_bias_b = R_0805(value="560")
r_bias_b[1] += b
r_bias_b[2] += gnd

# ---------- ESD protection: TPD4E05U06 ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += a           # D1+ protected A line
u2[2]  += gnd         # D1- return
u2[3]  += gnd         # GND
u2[4]  += b           # D2+ protected B line
u2[5]  += gnd         # D2- return
u2[6]  += NC
u2[7]  += NC
u2[8]  += gnd         # GND
u2[9]  += NC
u2[10] += NC

ERC()
