from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # 12 V driver supply
gate = Net("GATE")    # MOSFET gate drive output
gnd  = Net("GND")     # System ground

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate driver: UCC27511 (low-side non-isolated)
#   Pin 1 = VDD   Pin 2 = OUTH   Pin 3 = OUTL
#   Pin 4 = GND   Pin 5 = IN-    Pin 6 = IN+
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc          # VDD  -> 12 V supply
u1[2] += r_gate[1]    # OUTH -> series gate resistor
u1[3] += NC           # OUTL unused (low-side only configuration)
u1[4] += gnd          # GND
u1[5] += gnd          # IN-  -> logic reference (ground)
u1[6] += pwm          # IN+  -> logic-level PWM input

# ------------------------------------------------------------------
# Gate resistor (series) and gate pull-down
# ------------------------------------------------------------------
r_gate = R_0805(value="10k")     # series gate resistor
r_gate[2] += gate                # -> MOSFET gate

r_pd = R_0805(value="10k")       # gate pull-down
r_pd[1] += gate
r_pd[2] += gnd

# ------------------------------------------------------------------
# Decoupling: 100 nF between VDD and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
