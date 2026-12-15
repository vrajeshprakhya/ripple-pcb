from skidl import *

# ============================================================
# Nets
# ============================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
a_bus  = Net("A")
b_bus  = Net("B")
a_esd  = Net("A_ESD")
b_esd  = Net("B_ESD")

# ============================================================
# U1: SP3485 RS-485 half-duplex transceiver
# ============================================================
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd        # RO   -> RXD
u1[2] += de_re      # ~RE  <- DE_RE
u1[3] += de_re      # DE   <- DE_RE
u1[4] += txd        # DI   <- TXD
u1[5] += gnd        # GND
u1[6] += a_esd      # A    -> ESD-protected A line
u1[7] += b_esd      # B    -> ESD-protected B line
u1[8] += vdd3v3     # VCC  <- VDD3V3

# ============================================================
# C1: 100nF decoupling capacitor at the transceiver
# ============================================================
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd3v3
c1[2] += gnd

# ============================================================
# R_TERM: 120 ohm RS-485 characteristic termination (A to B)
# ============================================================
r_term = Part("test", "R", value="120", footprint="test:R_0805")
r_term[1] += a_bus
r_term[2] += b_bus

# ============================================================
# Bus biasing: pull-up on A, pull-down on B (560 ohm each)
# ============================================================
r_bias_a = Part("test", "R", value="560", footprint="test:R_0805")
r_bias_a[1] += a_bus
r_bias_a[2] += vdd3v3

r_bias_b = Part("test", "R", value="560", footprint="test:R_0805")
r_bias_b[1] += b_bus
r_bias_b[2] += gnd

# ============================================================
# U2: TPD4E05U06 ESD protection
#   Channel 1 (D1+/D1-) protects line A
#   Channel 2 (D2+/D2-) protects line B
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += a_bus     # D1+ -> A bus
u2[2]  += gnd       # D1- -> GND
u2[3]  += gnd       # GND
u2[4]  += b_bus     # D2+ -> B bus
u2[5]  += gnd       # D2- -> GND
u2[6]  += NC        # NC
u2[7]  += NC        # NC
u2[8]  += gnd       # GND
u2[9]  += NC        # NC
u2[10] += NC        # NC

# Connect transceiver A/B pins to the ESD-protected bus lines
u1[6] += u2[1]      # SP3485 A -> ESD D1+
u1[7] += u2[4]      # SP3485 B -> ESD D2+

ERC()
