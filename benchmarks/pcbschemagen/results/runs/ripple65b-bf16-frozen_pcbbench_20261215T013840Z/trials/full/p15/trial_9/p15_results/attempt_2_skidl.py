from skidl import *

# ============================================================
# Isolated Gate Driver - UCC5390E with bipolar secondary supply
# ============================================================

# ---------------- Nets (ports & internal) -------------------
pwm  = Net("PWM")     # Input: 3.3V PWM signal
vcc1 = Net("VCC1")    # Input: primary-side 3.3V supply
vcc2 = Net("VCC2")    # Input: isolated secondary +15V rail
vee2 = Net("VEE2")    # Input: isolated secondary -9V rail
out  = Net("OUT")     # Output: MOSFET gate drive (through gate resistor)
gnd1 = Net("GND1")    # Primary-side ground (logic domain)
gnd2 = Net("GND2")    # Secondary-side ground (isolated domain)

# ---------------- Passive templates -------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Passives ----------------------------------
# Gate resistor: series between driver OUT and MOSFET gate
r_gate = R_0805(value="10")

# Decoupling capacitors (100nF) - one per IC supply domain
c1 = C_0805(value="100nF")   # Primary side: VCC1 -> GND1
c2 = C_0805(value="100nF")   # Secondary side: VCC2 -> GND2

# ---------------- Isolated gate driver ----------------------
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1        # VCC1  - primary supply (3.3V)
u1[2] += pwm         # IN+   - PWM input
u1[3] += gnd1        # IN-   - primary ground reference
u1[4] += gnd1        # GND1  - primary ground
u1[5] += vcc2        # VCC2  - secondary +15V
u1[6] += r_gate[1]   # OUT   - gate drive through series resistor
u1[7] += gnd2        # GND2  - secondary ground (isolated 0V)
u1[8] += vee2        # VEE2  - secondary -9V rail

# ---------------- Connections -------------------------------
# Gate resistor -> OUT node (MOSFET gate)
r_gate[2] += out

# Primary-side decoupling: VCC1 to GND1
c1[1] += vcc1
c1[2] += gnd1

# Secondary-side decoupling: VCC2 to GND2
c2[1] += vcc2
c2[2] += gnd2

ERC()
