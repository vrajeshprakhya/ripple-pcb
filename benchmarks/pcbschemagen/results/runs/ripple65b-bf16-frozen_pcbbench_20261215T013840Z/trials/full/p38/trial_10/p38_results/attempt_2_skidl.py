from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD3V3")
gnd   = Net("GND")
txd   = Net("TXD")
rxd   = Net("RXD")
de_re = Net("DE_RE")
bus_a = Net("A")     # RS-485 non-inverting bus
bus_b = Net("B")     # RS-485 inverting bus

# ---------- Component templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- ICs ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[8] += vdd            # VCC
u1[5] += gnd            # GND
u1[4] += txd            # DI
u1[1] += rxd            # RO
u1[3] += de_re          # DE
u1[2] += de_re          # ~RE (tied together for half-duplex)
u1[6] += bus_a          # A
u1[7] += bus_b          # B

# ---------- 100nF decoupling ----------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- Termination resistor (120R across A-B) ----------
r_term = R_0805(value="120")
r_term[1] += bus_a
r_term[2] += bus_b

# ---------- Bus bias resistors (560R pull-up A, 560R pull-down B) ----------
r_bias_a = R_0805(value="560")
r_bias_a[1] += bus_a
r_bias_a[2] += vdd

r_bias_b = R_0805(value="560")
r_bias_b[1] += bus_b
r_bias_b[2] += gnd

# ---------- ESD protection (TPD4E05U06) ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
# Channel 1 protects A line: D1+ toward IC, D1- toward bus
u2[1] += bus_a          # D1+
u2[2] += bus_a          # D1-
# Channel 2 protects B line
u2[4] += bus_b          # D2+
u2[5] += bus_b          # D2-
# Ground pins
u2[3] += gnd            # GND
u2[8] += gnd            # GND
# No-connect pins
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

ERC()
