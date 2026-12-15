from skidl import *

# ---------- Nets ----------
vdd    = Net("VDD3V3")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")
de_re  = Net("DE_RE")
a      = Net("A")
b      = Net("B")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- SP3485 transceiver ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd      # RO  -> RXD
u1[2] += de_re    # ~RE <- DE_RE
u1[3] += de_re    # DE  <- DE_RE
u1[4] += txd      # DI  <- TXD
u1[5] += gnd      # GND
u1[6] += a        # A bus
u1[7] += b        # B bus
u1[8] += vdd      # VCC

# ---------- Decoupling capacitor ----------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- RS-485 termination (120 ohm across A/B) ----------
r_term = R_0805(value="120")
r_term[1] += a
r_term[2] += b

# ---------- Bus biasing resistors ----------
r_bias_a = R_0805(value="560")   # A pulled up to VDD3V3
r_bias_a[1] += a
r_bias_a[2] += vdd

r_bias_b = R_0805(value="560")   # B pulled down to GND
r_bias_b[1] += b
r_bias_b[2] += gnd

# ---------- ESD protection ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += a        # D1+ protected line -> A
u2[2] += b        # D1- protected line -> B
u2[3] += gnd      # GND
u2[4] += NC       # D2+ unused
u2[5] += NC       # D2- unused
u2[6] += NC       # NC
u2[7] += NC       # NC
u2[8] += gnd      # GND
u2[9] += NC       # NC
u2[10] += NC      # NC

ERC()
