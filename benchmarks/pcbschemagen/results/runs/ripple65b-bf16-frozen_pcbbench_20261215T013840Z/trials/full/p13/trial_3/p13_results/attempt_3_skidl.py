from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # 12 V driver supply
gate = Net("GATE")    # Output: MOSFET gate drive (after series resistor)
gnd  = Net("GND")     # Ground

# ------------------------------------------------------------------
# Series gate resistor (10 ohm) between driver output and GATE node
# ------------------------------------------------------------------
r_gate = Part("test", "R", value="10", footprint="test:R_0805")

# ------------------------------------------------------------------
# UCC27511 low-side gate driver
#   Pin 1 = VDD   -> VCC (12 V)
#   Pin 2 = OUTH  -> series gate resistor -> GATE
#   Pin 3 = OUTL  -> GND
#   Pin 4 = GND   -> GND
#   Pin 5 = IN-   -> GND
#   Pin 6 = IN+   -> PWM (logic-level input)
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc
u1[2] += r_gate[1]
u1[3] += gnd
u1[4] += gnd
u1[5] += gnd
u1[6] += pwm

# Gate resistor to output node
r_gate[2] += gate

# ------------------------------------------------------------------
# Power decoupling: 100 nF between VDD and GND of the driver
# ------------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc
c1[2] += gnd

ERC()
