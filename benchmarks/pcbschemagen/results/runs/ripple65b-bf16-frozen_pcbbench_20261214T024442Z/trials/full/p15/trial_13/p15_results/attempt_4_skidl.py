from skidl import *

# ============================================================
# Nets / Power Rails
# ============================================================
pwm     = Net("PWM")      # Primary PWM input (3.3 V logic)
vcc1    = Net("VCC1")     # Primary 3.3 V supply
vcc2    = Net("VCC2")     # Secondary +15 V rail
vee2    = Net("VEE2")     # Secondary -9 V rail
out     = Net("OUT")      # Gate drive output

gnd1    = Net("GND1")     # Primary ground
gnd2    = Net("GND2")     # Isolated secondary ground (0 V reference)

# ============================================================
# IC Templates
# ============================================================
UCC5390E = Part("test", "UCC5390E", TEMPLATE, footprint="test:UCC5390E")
MGJ2D121505SC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated gate driver
# ============================================================
u1 = UCC5390E()
u1[1] += vcc1              # VCC1  (primary supply)
u1[2] += pwm               # IN+   (PWM input)
u1[3] += gnd1              # IN-   (single-ended input reference)
u1[4] += gnd1              # GND1  (primary ground)
u1[5] += vcc2              # VCC2  (secondary +15 V)
u1[6] += out               # OUT   (gate driver output)
u1[7] += gnd2              # GND2  (secondary 0 V reference)
u1[8] += vee2              # VEE2  (secondary -9 V rail)

# ============================================================
# Isolated bipolar DC/DC (+15 / 0 / -9V)
# ============================================================
dc1 = MGJ2D121505SC()
dc1[1] += vcc1             # +VIN (primary +3.3 V)
dc1[2] += gnd1             # -VIN (primary ground)
dc1[5] += vee2             # -VOUT (secondary -9 V)
dc1[6] += gnd2             # 0V    (secondary 0 V reference)
dc1[7] += vcc2             # +VOUT (secondary +15 V)

# ============================================================
# Gate resistor
# ============================================================
r_gate = R_0805(value="10")
u1[6] += r_gate[1]
r_gate[2] += out

# ============================================================
# Decoupling capacitors (100 nF per IC per rail)
# ============================================================
# UCC5390E primary side
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary side
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Isolated DC/DC primary side
c3 = C_0805(value="100nF")
c3[1] += vcc1
c3[2] += gnd1

# Isolated DC/DC secondary side
c4 = C_0805(value="100nF")
c4[1] += vcc2
c4[2] += gnd2

ERC()
