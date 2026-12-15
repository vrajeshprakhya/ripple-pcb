from skidl import *

# ===================== Nets =====================
pwm  = Net("PWM")      # Logic-level PWM input
vcc  = Net("VCC")      # Gate-drive supply (12 V nominal)
gate = Net("GATE")     # Output: MOSFET gate drive (12 V)
gnd  = Net("GND")      # Ground

# ===================== Gate resistor =====================
# Series gate resistor between driver output and GATE net
r_gate = Part("test", "R", value="22", footprint="test:R_0805")

# ===================== Low-side gate driver =====================
# UCC27511: pins 1=VDD, 2=OUTH, 3=OUTL, 4=GND, 5=IN-, 6=IN+
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] = vcc          # VDD  -> gate-drive supply (12 V)
u1[4] = gnd          # GND
u1[5] = gnd          # IN-  -> tied to ground (single-ended logic input)
u1[6] = pwm          # IN+  -> logic-level PWM input
u1[2] = r_gate[1]    # OUTH -> series gate resistor
u1[3] = NC           # OUTL unused

# ===================== Gate resistor to output =====================
r_gate[2] = gate     # Gate resistor -> GATE output net

# ===================== Decoupling =====================
# 100 nF ceramic directly across driver VDD and GND
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] = vcc
c1[2] = gnd

ERC()
