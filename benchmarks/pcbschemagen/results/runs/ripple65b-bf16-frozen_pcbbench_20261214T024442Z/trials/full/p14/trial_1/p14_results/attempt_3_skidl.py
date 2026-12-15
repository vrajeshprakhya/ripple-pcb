from skidl import *

# ---------- Nets ----------
pwm_h = Net("PWM_H")   # High-side logic PWM input
pwm_l = Net("PWM_L")   # Low-side  logic PWM input
vcc   = Net("VCC")     # 12 V supply
ho    = Net("HO")      # High-side gate-drive output
lo    = Net("LO")      # Low-side  gate-drive output
vb    = Net("VB")      # Bootstrap high-side supply node (HB)
vs    = Net("VS")      # Switch node (HS)
gnd   = Net("GND")     # Ground

# ---------- Passives (define BEFORE use) ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_ho = R_0805(value="10")   # HO -> gate resistor -> HO node
r_lo = R_0805(value="10")   # LO -> gate resistor -> LO node

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")  # VDD/VSS decoupling
c2 = C_0805(value="1uF")    # Bootstrap capacitor: HB <-> HS

# ---------- IC: UCC27211 bootstrap half-bridge gate driver ----------
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc     # VDD  - logic supply (12 V)
u1[2] += vb      # HB   - bootstrap high-side supply node (output)
u1[3] += r_ho[1] # HO   - high-side output -> series gate resistor
u1[4] += vs      # HS   - switch node (output)
u1[5] += pwm_h   # HI   - high-side logic input
u1[6] += pwm_l   # LI   - low-side  logic input
u1[7] += gnd     # VSS  - ground
u1[8] += r_lo[1] # LO   - low-side output -> series gate resistor

# ---------- Gate resistor far ends -> output nodes ----------
r_ho[2] += ho
r_lo[2] += lo

# ---------- Decoupling: 100 nF between VDD and VSS ----------
c1[1] += vcc
c1[2] += gnd

# ---------- Bootstrap capacitor: HB (VB) <-> HS (VS) ----------
c2[1] += vb
c2[2] += vs

ERC()
