from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD3V3")
gnd   = Net("GND")
txd   = Net("TXD")
rxd   = Net("RXD")
de_re = Net("DE_RE")

# RS-485 bus nets (outputs)
a_bus = Net("A")
b_bus = Net("B")

# ---------- SP3485 RS-485 transceiver ----------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd        # RO  -> RXD
u1[2] += de_re      # ~RE <- DE_RE
u1[3] += de_re      # DE  <- DE_RE
u1[4] += txd        # DI  <- TXD
u1[5] += gnd        # GND
u1[6] += a_bus      # A   -> bus A
u1[7] += b_bus      # B   -> bus B
u1[8] += vdd        # VCC <- VDD3V3

# ---------- ESD protection: TPD4E05U06 ----------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += a_bus     # D1+ protected line A
u2[2]  += gnd       # D1- to GND
u2[3]  += gnd       # GND
u2[4]  += b_bus     # D2+ protected line B
u2[5]  += gnd       # D2- to GND
u2[6]  += NC
u2[7]  += NC
u2[8]  += gnd       # GND
u2[9]  += NC
u2[10] += NC

# ---------- Passives ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling capacitor for SP3485
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# RS-485 termination resistor (120 ohm across A and B)
r_term = R_0805(value="120")
r_term[1] += a_bus
r_term[2] += b_bus

# Bus biasing: pull-up on A to VDD3V3
r_pu = R_0805(value="560")
r_pu[1] += a_bus
r_pu[2] += vdd

# Bus biasing: pull-down on B to GND
r_pd = R_0805(value="560")
r_pd[1] += b_bus
r_pd[2] += gnd

ERC()
