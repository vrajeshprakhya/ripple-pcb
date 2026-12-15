from skidl import *

# ===================== Nets =====================
pwm  = Net("PWM")
vcc1 = Net("VCC1")
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
out  = Net("OUT")
gnd1 = Net("GND1")   # Primary-side ground (3.3V domain)
gnd2 = Net("GND2")   # Secondary-side 0V reference (isolated domain)

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Isolated Gate Driver: UCC5390E =====================
# Transfers PWM across the isolation barrier.
# Output swings between VEE2 (-9V) and VCC2 (+15V).
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1    # VCC1  - primary supply (3.3V)
u1[2] += pwm     # IN+   - PWM input
u1[3] += gnd1    # IN-   - primary ground reference
u1[4] += gnd1    # GND1  - primary ground
u1[5] += vcc2    # VCC2  - secondary +15V rail
u1[6] += out     # OUT   - gate driver output (through gate resistor)
u1[7] += gnd2    # GND2  - secondary 0V reference
u1[8] += vee2    # VEE2  - secondary -9V rail

# ===================== Isolated Bipolar DC/DC: MGJ2D121505SC =====================
# Provides +15V / 0V / -9V on the secondary (isolated) side.
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1    # +VIN  - primary +input
u2[2] += gnd1    # -VIN  - primary -input
u2[5] += vee2    # -VOUT - secondary -9V
u2[6] += gnd2    # 0V    - secondary 0V
u2[7] += vcc2    # +VOUT - secondary +15V

# ===================== Gate Resistor =====================
# Series resistor between driver output and MOSFET gate (OUT node).
r_gate = R_0805(value="10k")
u1[6] += r_gate[1]
r_gate[2] += out

# ===================== Decoupling Capacitors =====================
# Primary-side decoupling for UCC5390E (VCC1 to GND1)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary +15V decoupling for UCC5390E (VCC2 to GND2)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Secondary -9V rail decoupling (VEE2 to GND2)
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

ERC()
