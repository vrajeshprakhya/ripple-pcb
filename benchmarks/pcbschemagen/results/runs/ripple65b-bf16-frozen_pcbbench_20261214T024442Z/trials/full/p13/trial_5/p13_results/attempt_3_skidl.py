from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")
vcc  = Net("VCC")
gnd  = Net("GND")
gate = Net("GATE")

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Series gate resistor (10 ohm) between driver output and gate
# (instantiated BEFORE it is referenced)
# ------------------------------------------------------------------
r_gate = R_0805(value="10")

# ------------------------------------------------------------------
# Gate driver (low-side, non-isolated)
#   Pin 1: VDD   -> VCC
#   Pin 2: OUTH  -> series gate resistor -> GATE
#   Pin 3: OUTL  -> NC (unused for low-side drive)
#   Pin 4: GND   -> GND
#   Pin 5: IN-   -> GND (single-ended logic input)
#   Pin 6: IN+   -> PWM
# ------------------------------------------------------------------
drv = Part("test", "UCC27511", footprint="test:UCC27511")
drv[1] += vcc
drv[2] += r_gate[1]
drv[3] += NC
drv[4] += gnd
drv[5] += gnd
drv[6] += pwm

# Gate resistor far end -> GATE output node
r_gate[2] += gate

# ------------------------------------------------------------------
# Decoupling: 100 nF across driver VDD and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
