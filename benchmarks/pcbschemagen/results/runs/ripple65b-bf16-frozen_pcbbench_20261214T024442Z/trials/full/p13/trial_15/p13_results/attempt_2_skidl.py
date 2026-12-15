from skidl import *

# ============================================================
# Nets
# ============================================================
pwm  = Net("PWM")    # Logic-level PWM input
vcc  = Net("VCC")    # Driver supply (12 V nominal)
gate = Net("GATE")   # Gate drive output (12 V)
gnd  = Net("GND")    # Ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Passives
# ============================================================
# Series gate resistor (limits peak gate current, damps ringing)
r_gate = R_0805(value="10")

# Gate pull-down (keeps MOSFET off during startup / driver disabled)
r_pd   = R_0805(value="10k")

# 100 nF decoupling for the gate driver IC
c1     = C_0805(value="100nF")

# ============================================================
# Gate driver: UCC27511 (low-side, non-isolated)
#   Pin 1 = VDD, Pin 2 = OUTH, Pin 3 = OUTL,
#   Pin 4 = GND, Pin 5 = IN-,  Pin 6 = IN+
# ============================================================
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

u1[1] += vcc          # VDD  <- 12 V supply
u1[4] += gnd          # GND
u1[6] += pwm          # IN+  <- logic-level PWM
u1[5] += gnd          # IN-  (input common-mode reference)
u1[2] += r_gate[1]    # OUTH -> gate resistor
u1[3] += r_gate[1]    # OUTL -> tied to OUTH for single gate drive

# ============================================================
# Connections
# ============================================================
# Gate resistor bottom -> GATE output node
r_gate[2] += gate

# Gate pull-down to GND
r_pd[1] += gnd
r_pd[2] += gate

# Decoupling: VDD <-> GND
c1[1] += vcc
c1[2] += gnd

ERC()
