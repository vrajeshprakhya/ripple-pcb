from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD3V3")
gnd   = Net("GND")
txd   = Net("TXD")
rxd   = Net("RXD")
de_re = Net("DE_RE")
a_bus = Net("A")
b_bus = Net("B")

# ---------- RS-485 transceiver ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd        # RO  -> RXD
u1[2] += de_re      # ~RE -> DE_RE
u1[3] += de_re      # DE  -> DE_RE
u1[4] += txd        # DI  <- TXD
u1[5] += gnd        # GND
u1[6] += a_bus      # A
u1[7] += b_bus      # B
u1[8] += vdd        # VCC

# ---------- Decoupling capacitor (100 nF) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- Passives ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Bus termination (120 ohm across A-B)
r_term = R_0805(value="120")
r_term[1] += a_bus
r_term[2] += b_bus

# Bus biasing: pull-up on A, pull-down on B
r_pu = R_0805(value="560")
r_pu[1] += vdd
r_pu[2] += a_bus

r_pd = R_0805(value="560")
r_pd[1] += b_bus
r_pd[2] += gnd

# ---------- ESD protection ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += a_bus      # D1+ -> A
u2[2] += gnd        # D1- -> GND
u2[3] += gnd        # GND
u2[4] += b_bus      # D2+ -> B
u2[5] += gnd        # D2- -> GND
u2[6] += NC
u2[7] += NC
u2[8] += gnd        # GND
u2[9] += NC
u2[10] += NC

ERC()
