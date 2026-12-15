from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
pwm   = Net("PWM")      # 3.3 V logic input
vcc1  = Net("VCC1")     # 3.3 V primary supply
vcc2  = Net("VCC2")     # +15 V isolated secondary rail
vee2  = Net("VEE2")     # -9 V isolated secondary rail
out   = Net("OUT")      # Gate drive output (after gate resistor)

gnd1  = Net("GND1")     # Primary ground
gnd2  = Net("GND2")     # Secondary ground (DC/DC 0V)

# ---------------------------------------------------------------
# Templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# Gate resistor (defined BEFORE use): driver OUT -> gate resistor -> OUT node
# ---------------------------------------------------------------
r_gate = R_0805(value="10")
r_gate[2] += out

# ---------------------------------------------------------------
# Isolated gate driver (UCC5390E)
#   pin1  VCC1  -> primary supply
#   pin2  IN+   -> PWM
#   pin3  IN-   -> primary ground
#   pin4  GND1  -> primary ground
#   pin5  VCC2  -> +15 V isolated rail
#   pin6  OUT   -> through gate resistor
#   pin7  GND2  -> secondary ground
#   pin8  VEE2  -> -9 V isolated rail
# ---------------------------------------------------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1
u1[2] += pwm
u1[3] += gnd1
u1[4] += gnd1
u1[5] += vcc2
u1[6] += r_gate[1]
u1[7] += gnd2
u1[8] += vee2

# ---------------------------------------------------------------
# Isolated DC/DC (MGJ2D121505SC) - bipolar secondary supply
#   pin1  +VIN -> primary + (VCC1)
#   pin2  -VIN -> primary - (GND1)
#   pin5  -VOUT-> secondary - rail (-9 V) -> VEE2
#   pin6  0V   -> secondary ground reference -> GND2
#   pin7  +VOUT-> secondary + rail (+15 V) -> VCC2
# ---------------------------------------------------------------
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1
iso[2] += gnd1
iso[5] += vee2
iso[6] += gnd2
iso[7] += vcc2

# ---------------------------------------------------------------
# Decoupling capacitors (100 nF on every supply pair)
# ---------------------------------------------------------------
# Primary side decoupling (UCC5390E VCC1 / GND1)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary positive rail decoupling (VCC2 / GND2)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Secondary negative rail decoupling (VEE2 / GND2)
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

ERC()
