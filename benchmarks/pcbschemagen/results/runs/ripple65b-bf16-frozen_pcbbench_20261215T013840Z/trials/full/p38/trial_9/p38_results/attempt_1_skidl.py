from skidl import *

# ---------------- Nets ----------------
vdd    = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
a_bus  = Net("A")
b_bus  = Net("B")

# ---------------- ICs ----------------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# ---------------- Passives ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- SP3485 connections ----------------
u1[1] += rxd        # RO  -> RXD
u1[2] += de_re      # ~RE -> DE_RE (tied to DE for half-duplex direction control)
u1[3] += de_re      # DE  -> DE_RE
u1[4] += txd        # DI  <- TXD
u1[5] += gnd        # GND
u1[6] += u2[1]      # A   -> ESD D1+
u1[7] += u2[4]      # B   -> ESD D2+
u1[8] += vdd        # VCC -> VDD3V3

# ---------------- ESD protection (TPD4E05U06) ----------------
u2[1] += a_bus      # D1+ -> A bus (external side)
u2[2] += gnd        # D1- -> GND
u2[3] += gnd        # GND
u2[4] += b_bus      # D2+ -> B bus (external side)
u2[5] += gnd        # D2- -> GND
u2[6] += NC         # NC
u2[7] += NC         # NC
u2[8] += gnd        # GND
u2[9] += NC         # NC
u2[10] += NC        # NC

# ---------------- Termination resistor (120 ohm across A/B) ----------------
r_term = R_0805(value="120")
r_term[1] += a_bus
r_term[2] += b_bus

# ---------------- Bus bias resistors ----------------
r_bias_a = R_0805(value="560")   # pull-up on A
r_bias_a[1] += a_bus
r_bias_a[2] += vdd

r_bias_b = R_0805(value="560")   # pull-down on B
r_bias_b[1] += b_bus
r_bias_b[2] += gnd

# ---------------- Decoupling (100nF) ----------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
