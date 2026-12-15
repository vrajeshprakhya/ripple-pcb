from skidl import *

# ---------------------------------------------------------------
# Nets / power rails
# ---------------------------------------------------------------
pwm   = Net("PWM")      # 3.3 V PWM input
vcc1  = Net("VCC1")     # Primary supply (3.3 V)
vcc2  = Net("VCC2")     # Secondary positive rail (+15 V)
vee2  = Net("VEE2")     # Secondary negative rail (-9 V)
gnd1  = Net("GND1")     # Primary ground domain
gnd2  = Net("GND2")     # Secondary (isolated) ground reference
out   = Net("OUT")      # MOSFET gate drive output

# ---------------------------------------------------------------
# Passives via TEMPLATE
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistor: series between driver OUT and gate node
r_gate = R_0805(value="1k")

# ---------------------------------------------------------------
# Isolated gate driver UCC5390E
# ---------------------------------------------------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1            # VCC1  – primary supply
u1[2] += pwm             # IN+   – PWM input
u1[3] += gnd1            # IN-   – primary ground reference
u1[4] += gnd1            # GND1  – primary ground
u1[5] += vcc2            # VCC2  – secondary +15 V
u1[6] += r_gate[1]       # OUT   – through gate resistor
u1[7] += gnd2            # GND2  – secondary ground reference
u1[8] += vee2            # VEE2  – secondary -9 V

# Gate resistor to output node (MOSFET gate, not included)
r_gate[2] += out

# ---------------------------------------------------------------
# Decoupling capacitors (100 nF) for every IC supply pin
# ---------------------------------------------------------------
c1 = C_0805(value="100nF")   # VCC1 – GND1
c1[1] += vcc1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # VCC2 – GND2
c2[1] += vcc2
c2[2] += gnd2

c3 = C_0805(value="100nF")   # VEE2 – GND2
c3[1] += vee2
c3[2] += gnd2

ERC()
