from skidl import *

# ============================================================
#  Isolated Gate Driver  (UCC5390E + MGJ2D121505SC)
#  Primary: 3.3 V logic  |  Secondary: +15 V / 0 V / -9 V
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")      # 3.3 V PWM input
vcc1 = Net("VCC1")     # Primary +3.3 V supply
vcc2 = Net("VCC2")     # Secondary +15 V rail
vee2 = Net("VEE2")     # Secondary -9 V rail
out  = Net("OUT")      # Gate drive output

gnd1 = Net("GND1")     # Primary-side ground
gnd2 = Net("GND2")     # Secondary-side ground (0 V reference)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistor ----------------
r_gate = R_0805(value="10")     # 10 ohm series gate resistor
r_gate[2] += out                # resistor -> OUT node

# ---------------- Isolated gate driver: UCC5390E ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1                   # VCC1  primary +3.3 V
u1[2] += pwm                    # IN+   PWM input
u1[3] += gnd1                   # IN-   primary ground reference
u1[4] += gnd1                   # GND1  primary ground
u1[5] += vcc2                   # VCC2  secondary +15 V
u1[6] += r_gate[1]              # OUT   -> gate resistor -> OUT node
u1[7] += gnd2                   # GND2  secondary 0 V
u1[8] += vee2                   # VEE2  secondary -9 V

# ---------------- Isolated bipolar DC/DC: MGJ2D121505SC ----------------
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1                   # +VIN   primary + input
u2[2] += gnd1                   # -VIN   primary - input
u2[5] += vee2                   # -VOUT  secondary -9 V
u2[6] += gnd2                   # 0V     secondary 0 V reference
u2[7] += vcc2                   # +VOUT  secondary +15 V

# ---------------- Decoupling capacitors (100 nF each) ----------------
# UCC5390E primary supply
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary +15 V rail
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# UCC5390E secondary -9 V rail
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

# Isolated DC/DC primary input
c4 = C_0805(value="100nF")
c4[1] += vcc1
c4[2] += gnd1

# Isolated DC/DC secondary +15 V output
c5 = C_0805(value="100nF")
c5[1] += vcc2
c5[2] += gnd2

# Isolated DC/DC secondary -9 V output
c6 = C_0805(value="100nF")
c6[1] += vee2
c6[2] += gnd2

ERC()
