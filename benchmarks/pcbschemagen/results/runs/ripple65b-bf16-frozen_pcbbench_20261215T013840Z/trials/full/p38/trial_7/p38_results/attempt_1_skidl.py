from skidl import *

# ---------- Nets (input/output node names) ----------
vdd    = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
a_bus  = Net("A")
b_bus  = Net("B")

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- SP3485 RS-485 half-duplex transceiver ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd       # RO  -> RXD
u1[2] += de_re     # ~RE -> DE_RE
u1[3] += de_re     # DE  -> DE_RE  (tied together for half-duplex)
u1[4] += txd       # DI  <- TXD
u1[5] += gnd       # GND
u1[6] += a_bus     # A   -> bus A
u1[7] += b_bus     # B   -> bus B
u1[8] += vdd       # VCC -> VDD3V3

# ---------- Decoupling capacitor (100nF) on SP3485 supply ----------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- RS-485 bus termination (120 ohm across A and B) ----------
r_term = R_0805(value="120")
r_term[1] += a_bus
r_term[2] += b_bus

# ---------- Bus biasing resistors ----------
# Pull-up on A to VDD3V3, pull-down on B to GND (560 ohm each)
r_bias_a = R_0805(value="560")
r_bias_a[1] += a_bus
r_bias_a[2] += vdd

r_bias_b = R_0805(value="560")
r_bias_b[1] += b_bus
r_bias_b[2] += gnd

# ---------- ESD protection on the bus lines ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += a_bus     # D1+ -> A
u2[2] += gnd       # D1- -> GND
u2[3] += gnd       # GND
u2[4] += b_bus     # D2+ -> B
u2[5] += gnd       # D2- -> GND
u2[6] += NC        # NC
u2[7] += NC        # NC
u2[8] += gnd       # GND
u2[9] += NC        # NC
u2[10] += NC       # NC

ERC()
