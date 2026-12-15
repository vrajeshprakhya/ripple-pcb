from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vcc   = Net("VCC")    # 12V logic / driver supply input
gnd   = Net("GND")    # Ground
pwm_h = Net("PWM_H")  # High-side logic PWM input
pwm_l = Net("PWM_L")  # Low-side logic PWM input
ho    = Net("HO")     # High-side gate drive output
lo    = Net("LO")     # Low-side gate drive output
vb    = Net("VB")     # Bootstrap supply node (HB)
vs    = Net("VS")     # Switch node (HS)

# ------------------------------------------------------------------
# Gate resistors (series with driver outputs) - define FIRST
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_ho = R_0805(value="10")
r_lo = R_0805(value="10")

# ------------------------------------------------------------------
# Bootstrap capacitor
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_boot = C_0805(value="1uF")

# ------------------------------------------------------------------
# Decoupling capacitor (VDD to VSS)
# ------------------------------------------------------------------
c_dec = C_0805(value="100nF")

# ------------------------------------------------------------------
# Gate driver IC (bootstrap half-bridge, integrated bootstrap diode)
# ------------------------------------------------------------------
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc      # VDD  - driver supply (12V)
u1[7] += gnd      # VSS  - ground
u1[5] += pwm_h    # HI   - high-side logic input
u1[6] += pwm_l    # LI   - low-side logic input
u1[2] += vb       # HB   - bootstrap node
u1[4] += vs       # HS   - switch node
u1[3] += r_ho[1]  # HO   - high-side output through gate resistor
u1[8] += r_lo[1]  # LO   - low-side output through gate resistor

# ------------------------------------------------------------------
# Complete the passive connections
# ------------------------------------------------------------------
r_ho[2] += ho
r_lo[2] += lo

c_boot[1] += vb
c_boot[2] += vs

c_dec[1] += vcc
c_dec[2] += gnd

ERC()
