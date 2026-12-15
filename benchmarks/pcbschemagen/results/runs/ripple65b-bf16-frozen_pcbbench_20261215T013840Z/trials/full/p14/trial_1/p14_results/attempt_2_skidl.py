from skidl import *

# ---------- Nets ----------
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc   = Net("VCC")
gnd   = Net("GND")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# ---------- Passives (templates) ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (series with driver outputs)
r_ho = R_0805(value="10")
r_lo = R_0805(value="10")

# Decoupling capacitor for the driver IC (VDD to GND)
c1 = C_0805(value="100nF")

# Bootstrap capacitor: HB (pin 2) to HS (pin 4)
c2 = C_0805(value="1uF")

# ---------- Gate driver: UCC27211 (bootstrap half-bridge, integrated bootstrap diode) ----------
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power
u1[1] += vcc      # VDD  = 12 V supply
u1[7] += gnd      # VSS  = ground

# Logic inputs
u1[5] += pwm_h    # HI = PWM high-side input
u1[6] += pwm_l    # LI = PWM low-side input

# Bootstrap / switch node outputs
u1[2] += vb       # HB = bootstrap (VB) output node
u1[4] += vs       # HS = high-side switch node (VS) output node

# Bootstrap capacitor between HB and HS
u1[2] += c2[1]
u1[4] += c2[2]

# Gate outputs through series gate resistors
u1[3] += r_ho[1]  # HO -> gate resistor
u1[8] += r_lo[1]  # LO -> gate resistor

# Gate resistor far ends -> output nodes (would drive MOSFET gates)
r_ho[2] += ho
r_lo[2] += lo

# ---------- Decoupling ----------
c1[1] += vcc
c1[2] += gnd

ERC()
