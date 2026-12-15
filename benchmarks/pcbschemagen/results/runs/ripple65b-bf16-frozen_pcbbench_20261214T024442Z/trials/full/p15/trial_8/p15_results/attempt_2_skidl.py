from skidl import *

# ============================================================
# Isolated Gate Driver with Bipolar (+15V / -9V) Secondary Supply
# ============================================================

# ---------------- Nets ----------------
pwm  = Net("PWM")     # 3.3V PWM input
vcc1 = Net("VCC1")    # Primary supply (3.3V)
vcc2 = Net("VCC2")    # Secondary positive rail (+15V)
vee2 = Net("VEE2")    # Secondary negative rail (-9V)
out  = Net("OUT")     # Output node (MOSFET gate after gate resistor)

gnd1 = Net("GND1")    # Primary ground domain
gnd2 = Net("GND2")    # Isolated secondary ground domain

# ---------------- Passive Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate Resistor (series to MOSFET gate) ----------------
r_gate = R_0805(value="10")
r_gate[2] += out

# ---------------- Isolated Single-Channel Gate Driver (UCC5390E) ----------------
# Primary side: VCC1 (pin1), IN+ (pin2), IN- (pin3), GND1 (pin4)
# Secondary side: VCC2 (pin5), OUT (pin6), GND2 (pin7), VEE2 (pin8)
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += vcc1          # VCC1 - primary supply
u1[2] += pwm           # IN+  - PWM input
u1[3] += gnd1          # IN-  - primary ground reference
u1[4] += gnd1          # GND1 - primary ground
u1[5] += vcc2          # VCC2 - secondary +15V
u1[6] += r_gate[1]     # OUT  - through series gate resistor
u1[7] += gnd2          # GND2 - isolated secondary ground
u1[8] += vee2          # VEE2 - secondary -9V

# ---------------- Isolated DC/DC Converter (MGJ2D121505SC) ----------------
# Primary: +VIN (pin1), -VIN (pin2)
# Secondary: -VOUT (pin5), 0V (pin6), +VOUT (pin7)
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1         # +VIN - primary positive input
iso[2] += gnd1         # -VIN - primary negative input
iso[5] += vee2         # -VOUT - secondary negative output (-9V)
iso[6] += gnd2         # 0V    - secondary ground reference
iso[7] += vcc2         # +VOUT - secondary positive output (+15V)

# ---------------- Decoupling Capacitors (100nF each IC supply/GND pair) ----------------

# UCC5390E - primary supply decoupling (VCC1 to GND1)
c_u1_pri = C_0805(value="100nF")
c_u1_pri[1] += vcc1
c_u1_pri[2] += gnd1

# UCC5390E - secondary positive supply decoupling (VCC2 to GND2)
c_u1_sec = C_0805(value="100nF")
c_u1_sec[1] += vcc2
c_u1_sec[2] += gnd2

# UCC5390E - secondary negative rail decoupling (VEE2 to GND2)
c_u1_vee = C_0805(value="100nF")
c_u1_vee[1] += vee2
c_u1_vee[2] += gnd2

# Isolated DC/DC - primary input decoupling (+VIN to -VIN)
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vcc1
c_iso_pri[2] += gnd1

# Isolated DC/DC - secondary positive output decoupling (+VOUT to 0V)
c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vcc2
c_iso_sec[2] += gnd2

# Isolated DC/DC - secondary negative output decoupling (-VOUT to 0V)
c_iso_neg = C_0805(value="100nF")
c_iso_neg[1] += vee2
c_iso_neg[2] += gnd2

ERC()
