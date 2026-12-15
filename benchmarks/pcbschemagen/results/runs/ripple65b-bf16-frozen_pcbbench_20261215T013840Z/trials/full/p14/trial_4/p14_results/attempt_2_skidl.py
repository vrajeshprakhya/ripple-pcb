from skidl import *

# ---- Nets ----
vcc   = Net("VCC")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")
gnd   = Net("GND")

# ---- IC: Bootstrap half-bridge gate driver (bootstrap diode integrated) ----
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc      # VDD  - logic supply (12V)
u1[2] += vb       # HB   - bootstrap voltage output
u1[3] += ho       # HO   - high-side gate drive output
u1[4] += vs       # HS   - switch node output
u1[5] += pwm_h    # HI   - high-side PWM input
u1[6] += pwm_l    # LI   - low-side PWM input
u1[7] += gnd      # VSS  - ground

# ---- Gate resistors (series with driver outputs) ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_ho = R_0805(value="10k")
r_lo = R_0805(value="10k")

u1[3] += r_ho[1]
r_ho[2] += ho

u1[8] += r_lo[1]
r_lo[2] += lo

# ---- Bootstrap capacitor: HB (VB) to HS (VS) ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_boot = C_0805(value="1uF")
c_boot[1] += vb
c_boot[2] += vs

# ---- Decoupling capacitor (VDD to GND) ----
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
