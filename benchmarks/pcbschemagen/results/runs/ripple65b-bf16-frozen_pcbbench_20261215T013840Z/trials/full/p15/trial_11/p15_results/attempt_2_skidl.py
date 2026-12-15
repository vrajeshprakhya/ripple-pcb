from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar +/-15V/-9V Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V logic PWM input
vcc1 = Net("VCC1")    # Primary supply (3.3V)
vcc2 = Net("VCC2")    # Isolated +15V rail
vee2 = Net("VEE2")    # Isolated -9V rail
out  = Net("OUT")     # Gate drive output (to MOSFET gate)
gnd1 = Net("GND1")    # Primary-side ground
gnd2 = Net("GND2")    # Isolated secondary-side ground

# ---------------- Passive Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate Resistor ----------------
r_gate = R_0805(value="10")

# ---------------- Isolated Gate Driver (UCC5390E) ----------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1       # VCC1  - primary supply (3.3V)
u1[2] += pwm        # IN+   - PWM input
u1[3] += gnd1       # IN-   - differential input return
u1[4] += gnd1       # GND1  - primary ground
u1[5] += vcc2       # VCC2  - isolated +15V rail
u1[6] += r_gate[1]  # OUT   - driver output -> gate resistor
u1[7] += gnd2       # GND2  - isolated 0V rail
u1[8] += vee2       # VEE2  - isolated -9V rail

# ---------------- Isolated Bipolar DC/DC (MGJ2D121505SC) ----------------
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u2[1] += vcc1       # +VIN  - primary +3.3V in
u2[2] += gnd1       # -VIN  - primary ground
u2[7] += vcc2       # +VOUT - isolated +15V out
u2[6] += gnd2       # 0V    - isolated 0V out
u2[5] += vee2       # -VOUT - isolated -9V out

# ---------------- Gate Drive Output ----------------
r_gate[2] += out    # gate resistor -> OUT (MOSFET gate node)

# ---------------- Decoupling Capacitors ----------------
# Primary side decoupling (VCC1 - GND1)
c1 = C_0805(value="100nF")
c1[1] += vcc1
c1[2] += gnd1

# Secondary positive rail decoupling (VCC2 - GND2)
c2 = C_0805(value="100nF")
c2[1] += vcc2
c2[2] += gnd2

# Secondary negative rail decoupling (VEE2 - GND2)
c3 = C_0805(value="100nF")
c3[1] += vee2
c3[2] += gnd2

ERC()
