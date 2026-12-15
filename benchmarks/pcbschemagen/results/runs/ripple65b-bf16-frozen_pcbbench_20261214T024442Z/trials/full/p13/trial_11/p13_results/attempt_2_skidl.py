from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # Driver supply (12 V in this design)
gnd  = Net("GND")     # Common ground
gate = Net("GATE")    # Output node to external MOSFET gate

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate resistor (series, between driver output and MOSFET gate)
# ------------------------------------------------------------------
r_gate = R_0805(value="10")

# ------------------------------------------------------------------
# Gate pull-down (keeps MOSFET OFF when driver is disabled)
# ------------------------------------------------------------------
r_pd = R_0805(value="10k")

# ------------------------------------------------------------------
# Decoupling capacitor for the gate driver IC
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")

# ------------------------------------------------------------------
# UCC27511 — low-side non-isolated gate driver
#   Pin 1: VDD      -> VCC
#   Pin 2: OUTH     -> series gate resistor -> GATE
#   Pin 3: OUTL     -> NC (low-side only, unused)
#   Pin 4: GND      -> GND
#   Pin 5: IN-      -> GND (single-ended logic input configuration)
#   Pin 6: IN+      -> PWM
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc
u1[2] += r_gate[1]
u1[3] += NC
u1[4] += gnd
u1[5] += gnd
u1[6] += pwm

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Driver output -> gate resistor -> GATE node
r_gate[2] += gate

# Gate pull-down to ground
r_pd[1] += gate
r_pd[2] += gnd

# Decoupling: VCC to GND at the IC
c1[1] += vcc
c1[2] += gnd

ERC()
