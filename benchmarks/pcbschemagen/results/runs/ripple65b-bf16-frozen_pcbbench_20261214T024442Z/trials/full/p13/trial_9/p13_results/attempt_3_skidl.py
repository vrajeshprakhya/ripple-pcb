from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
pwm  = Net("PWM")        # Logic-level PWM input
vcc  = Net("VCC")        # Driver supply (12 V gate-drive rail)
gate = Net("GATE")       # Output node: MOSFET gate drive
gnd  = Net("GND")        # Low-side ground reference
gate_drv = Net("GATE_DRV")  # Internal driver output node (before gate resistor)

# ----------------------------------------------------------------------
# Gate driver: UCC27511 (low-side, non-isolated)
#   pin 1 = VDD   -> VCC
#   pin 2 = OUTH  -> gate_drv
#   pin 3 = OUTL  -> gate_drv
#   pin 4 = GND   -> GND
#   pin 5 = IN-   -> GND
#   pin 6 = IN+   -> PWM
# ----------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc
u1[2] += gate_drv
u1[3] += gate_drv
u1[4] += gnd
u1[5] += gnd
u1[6] += pwm

# ----------------------------------------------------------------------
# Series gate resistor (10 ohm, E24) between driver output and GATE
# ----------------------------------------------------------------------
r1 = Part("test", "R", value="10", footprint="test:R_0805")
gate_drv += r1[1]
r1[2] += gate

# ----------------------------------------------------------------------
# 100 nF decoupling for the gate driver IC (VDD <-> GND)
# ----------------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc
c1[2] += gnd

ERC()
