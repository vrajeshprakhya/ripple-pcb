from skidl import *

# ============================================================
#  Isolated Gate Driver  (UCC5390E)  +  Gate Resistor
#  Primary: 3.3V  |  Secondary: +15V / -9V (isolated)
# ============================================================

# ---------- Nets ----------
pwm   = Net("PWM")     # Primary PWM input (3.3V logic)
vcc1  = Net("VCC1")    # Primary supply (3.3V)
vcc2  = Net("VCC2")    # Secondary +15V (isolated)
vee2  = Net("VEE2")    # Secondary -9V  (isolated)
out   = Net("OUT")     # Gate drive output (to MOSFET gate)

gnd1  = Net("GND1")    # Primary-side ground
gnd2  = Net("GND2")    # Secondary-side (isolated) ground

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Gate resistor (series with driver output) ----------
r_gate = R_0805(value="10")

# ---------- Isolated gate driver ----------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1          # VCC1  - primary supply (3.3V)
u1[2] += pwm           # IN+   - PWM input
u1[3] += gnd1          # IN-   - primary ground reference
u1[4] += gnd1          # GND1  - primary ground
u1[5] += vcc2          # VCC2  - secondary +15V
u1[6] += r_gate[1]     # OUT   - through gate resistor
u1[7] += gnd2          # GND2  - secondary (isolated) ground
u1[8] += vee2          # VEE2  - secondary -9V

# ---------- Gate resistor output ----------
r_gate[2] += out       # OUT node drives external MOSFET gate

# ---------- Decoupling capacitors (100nF) ----------
# Primary supply decoupling
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary +15V decoupling
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Secondary -9V decoupling
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

ERC()
