from skidl import *

# ===================== Nets =====================
pwm   = Net("PWM")     # Primary-side PWM input (3.3 V logic)
vcc1  = Net("VCC1")    # Primary supply (input)
vcc2  = Net("VCC2")    # Secondary +15 V rail (isolated)
vee2  = Net("VEE2")    # Secondary -9 V rail (isolated)
out   = Net("OUT")     # Gate drive output (to MOSFET gate externally)
gnd1  = Net("GND1")    # Primary ground domain
gnd2  = Net("GND2")    # Secondary ground domain (0 V reference)

# ===================== Passive Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Gate Resistor =====================
# Series gate resistor: driver OUT -> gate resistor -> OUT node (to MOSFET gate)
r_gate = R_0805(value="10")

# ===================== Isolated Gate Driver (UCC5390E) =====================
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1          # VCC1 - primary supply
u1[2] += pwm           # IN+  - PWM input
u1[3] += gnd1          # IN-  - primary reference
u1[4] += gnd1          # GND1 - primary ground
u1[5] += vcc2          # VCC2 - secondary +15 V supply
u1[6] += r_gate[1]     # OUT  - gate driver output -> gate resistor
u1[7] += gnd2          # GND2 - secondary 0 V reference
u1[8] += vee2          # VEE2 - secondary -9 V rail

# ===================== Isolated Bipolar DC/DC (+15V / -9V) =====================
# MGJ2D121505SC: provides isolated bipolar supply for the secondary side
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1         # +VIN - primary positive input
iso[2] += gnd1         # -VIN - primary negative input
iso[5] += vee2         # -VOUT - secondary negative output (-9 V)
iso[6] += gnd2         # 0V    - secondary 0 V reference
iso[7] += vcc2         # +VOUT - secondary positive output (+15 V)

# ===================== Gate Resistor -> OUT =====================
r_gate[2] += out       # Gate resistor -> OUT node (MOSFET gate externally)

# ===================== Decoupling Capacitors =====================
# Primary-side decoupling (UCC5390E + MGJ2D121505SC primary side)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary-side decoupling (UCC5390E + MGJ2D121505SC secondary side)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

ERC()
