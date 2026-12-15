from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # 12 V gate-drive supply
gate = Net("GATE")    # Driver output -> MOSFET gate (through gate resistor)
gnd  = Net("GND")     # Logic / driver ground reference

# ------------------------------------------------------------------
# Gate resistor: series element between driver output and MOSFET gate
# ------------------------------------------------------------------
r_gate = Part("test", "R", value="10", footprint="test:R_0805")

# ------------------------------------------------------------------
# UCC27511 low-side non-isolated gate driver
#   Pin 1 = VDD   -> VCC (12 V)
#   Pin 2 = OUTH  -> gate resistor -> GATE
#   Pin 3 = OUTL  -> NC (unused for simple PWM drive)
#   Pin 4 = GND   -> GND
#   Pin 5 = IN-   -> GND (logic reference)
#   Pin 6 = IN+   -> PWM (logic-level input)
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc              # VDD supply
u1[2] += r_gate[1]        # OUTH -> series gate resistor
u1[3] += NC               # OUTL unused
u1[4] += gnd              # Driver ground
u1[5] += gnd              # IN- tied to ground reference
u1[6] += pwm              # IN+ driven by logic-level PWM

r_gate[2] += gate         # Gate resistor -> GATE output node

# ------------------------------------------------------------------
# Decoupling: 100 nF between VDD and GND for the driver IC
# ------------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc
c1[2] += gnd

ERC()
