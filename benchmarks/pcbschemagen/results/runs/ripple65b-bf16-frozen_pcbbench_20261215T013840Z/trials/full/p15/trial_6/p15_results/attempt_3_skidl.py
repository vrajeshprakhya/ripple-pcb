from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
pwm   = Net("PWM")     # Primary-side 3.3V PWM input
vcc1  = Net("VCC1")    # Primary 3.3V supply
vcc2  = Net("VCC2")    # Secondary +15V (isolated)
vee2  = Net("VEE2")    # Secondary -9V  (isolated)
out   = Net("OUT")     # Gate drive output (after gate resistor)

gnd1  = Net("GND1")    # Primary ground domain
gnd2  = Net("GND2")    # Secondary ground domain (isolated 0V)

# ----------------------------------------------------------------------
# Gate resistor (instantiated FIRST so it can be referenced below)
# ----------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate = R_0805(value="10")
r_gate[2] += out       # resistor -> gate node OUT

# ----------------------------------------------------------------------
# Decoupling capacitors (100nF on every IC supply/ground pair)
# ----------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# UCC5390E primary supply decoupling
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary supply decoupling
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# UCC5390E negative rail decoupling
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

# MGJ2D121505SC primary supply decoupling
c4 = C_0805(value="100nF")
c4[1] += vcc1
c4[2] += gnd1

# ----------------------------------------------------------------------
# Isolated gate driver: UCC5390E
# ----------------------------------------------------------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1          # VCC1  - primary supply
u1[2] += pwm           # IN+   - PWM input
u1[3] += gnd1          # IN-   - primary ground reference
u1[4] += gnd1          # GND1  - primary ground
u1[5] += vcc2          # VCC2  - secondary +15V
u1[6] += r_gate[1]     # OUT   - through gate resistor
u1[7] += gnd2          # GND2  - secondary 0V
u1[8] += vee2          # VEE2  - secondary -9V

# ----------------------------------------------------------------------
# Isolated bipolar DC/DC: MGJ2D121505SC (+15V / -9V)
# ----------------------------------------------------------------------
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1         # +VIN  - primary +input
iso[2] += gnd1         # -VIN  - primary -input
iso[5] += vee2         # -VOUT - secondary -9V
iso[6] += gnd2         # 0V    - secondary 0V
iso[7] += vcc2         # +VOUT - secondary +15V

ERC()
