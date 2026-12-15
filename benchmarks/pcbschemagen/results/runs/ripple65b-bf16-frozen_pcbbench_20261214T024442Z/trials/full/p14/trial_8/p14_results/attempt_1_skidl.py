from skidl import *

# ---- Nets ----
vcc   = Net("VCC")
gnd   = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho    = Net("HO")
lo    = Net("LO")
vb    = Net("VB")
vs    = Net("VS")

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Gate driver IC (bootstrap half-bridge, internal bootstrap diode) ----
u1 = Part("test", "UCC27211", footprint="test:UCC27211")
u1[1] += vcc      # VDD  (12V supply)
u1[2] += vb       # HB   (bootstrap voltage output)
u1[3] += ho       # HO   (high-side output)
u1[4] += vs       # HS   (switch node)
u1[5] += pwm_h    # HI   (high-side logic input)
u1[6] += pwm_l    # LI   (low-side logic input)
u1[7] += gnd      # VSS  (ground)

# ---- Decoupling capacitor: VDD to GND ----
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# ---- Bootstrap capacitor: HB to HS ----
c2 = C_0805(value="100nF")
c2[1] += vb
c2[2] += vs

# ---- Gate resistors (series to HO/LO outputs) ----
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

u1[3] += r1[1]
r1[2] += ho

u1[8] += r2[1]
r2[2] += lo

ERC()
