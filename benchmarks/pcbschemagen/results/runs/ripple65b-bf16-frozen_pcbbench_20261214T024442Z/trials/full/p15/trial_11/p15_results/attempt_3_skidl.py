from skidl import *

# ------------------------------------------------------------------
# Nets (unique names per domain)
# ------------------------------------------------------------------
pwm   = Net("PWM")        # 3.3V logic input
vcc1  = Net("VCC1")       # Primary +3.3V supply
vcc2  = Net("VCC2")       # Secondary +15V rail
vee2  = Net("VEE2")       # Secondary -9V rail
out   = Net("OUT")        # Gate drive output (to MOSFET gate)

gnd1  = Net("GND1")       # Primary logic ground
gnd2  = Net("GND2")       # Secondary 0V reference (isolated)

# ------------------------------------------------------------------
# Gate resistor (isolated side, series with driver OUT)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate = R_0805(value="10")
r_gate[1] += NC           # placeholder, will be connected below
r_gate[2] += out          # gate resistor -> OUT node (MOSFET gate)

# ------------------------------------------------------------------
# Isolated gate driver: UCC5390E
#   Primary side : VCC1 / GND1
#   Secondary    : VCC2 / GND2 / VEE2
# ------------------------------------------------------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1             # VCC1  (primary supply)
u1[2] += pwm              # IN+   (PWM input)
u1[3] += gnd1             # IN-   (primary ground reference)
u1[4] += gnd1             # GND1  (primary ground)
u1[5] += vcc2             # VCC2  (secondary +15V)
u1[6] += r_gate[1]        # OUT   -> gate resistor
u1[7] += gnd2             # GND2  (secondary 0V)
u1[8] += vee2             # VEE2  (secondary -9V)

# ------------------------------------------------------------------
# Isolated bipolar DC/DC: MGJ2D121505SC
#   Primary : +VIN / -VIN  (3.3V logic)
#   Secondary: +VOUT / 0V / -VOUT  (+15V / 0V / -9V)
# ------------------------------------------------------------------
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1             # +VIN  (primary +3.3V)
u2[2] += gnd1             # -VIN  (primary ground)
u2[5] += vee2             # -VOUT (secondary -9V)
u2[6] += gnd2             # 0V    (secondary 0V reference)
u2[7] += vcc2             # +VOUT (secondary +15V)

# ------------------------------------------------------------------
# Decoupling capacitors (100nF each)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling for UCC5390E (VCC1 - GND1)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary-side decoupling for UCC5390E (VCC2 - GND2)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Primary-side decoupling for isolated DC/DC (VIN+ - VIN-)
c3 = C_0805(value="100nF")
c3[1] += vcc1
c3[2] += gnd1

ERC()
