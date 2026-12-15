from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vcc  = Net("VCC")     # 12 V gate-driver supply
gnd  = Net("GND")     # Common ground
pwm  = Net("PWM")     # Logic-level PWM input
gate = Net("GATE")    # Gate drive output (0 to 12 V)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# UCC27511 - low-side non-isolated gate driver
#   Pin 1: VDD   Pin 2: OUTH   Pin 3: OUTL
#   Pin 4: GND   Pin 5: IN-    Pin 6: IN+
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

u1[1] += vcc          # VDD  -> 12 V supply
u1[4] += gnd          # GND  -> common ground
u1[6] += pwm          # IN+  <- logic-level PWM
u1[5] += gnd          # IN-  -> ground (defines logic threshold)

# ------------------------------------------------------------------
# Series gate resistor: driver outputs -> GATE
# Both OUTH and OUTL are tied to one end of R_gate
# ------------------------------------------------------------------
r_gate = R_0805(value="10")
u1[2] += r_gate[1]    # OUTH through gate resistor
u1[3] += r_gate[1]    # OUTL through gate resistor
r_gate[2] += gate     # -> GATE output node

# ------------------------------------------------------------------
# Gate pull-down: keeps MOSFET off when driver is disabled/unpowered
# ------------------------------------------------------------------
r_gd = R_0805(value="10k")
gate += r_gd[1]
r_gd[2] += gnd

# ------------------------------------------------------------------
# Decoupling capacitor: 100 nF between VDD and GND for the IC
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
