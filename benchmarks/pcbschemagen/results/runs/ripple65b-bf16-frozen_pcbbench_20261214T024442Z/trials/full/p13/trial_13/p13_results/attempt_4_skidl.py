from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vcc  = Net("VCC")     # 12 V driver supply (matches 12 V gate output)
gnd  = Net("GND")     # Single low-impedance ground reference
pwm  = Net("PWM")     # Logic-level PWM input (0-9 V compatible)
gate = Net("GATE")    # Gate drive output net (12 V swing)

# ---------------------------------------------------------------
# Gate driver: UCC27511 (low-side, non-isolated)
#   Pin 1 = VDD, Pin 2 = OUTH, Pin 3 = OUTL,
#   Pin 4 = GND, Pin 5 = IN-,  Pin 6 = IN+
# ---------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

u1[1] += vcc          # VDD  -> 12 V supply
u1[4] += gnd          # GND  -> ground reference
u1[5] += gnd          # IN-  -> tied to GND for single-ended input
u1[6] += pwm          # IN+  -> logic-level PWM input

# ---------------------------------------------------------------
# Gate resistor: 100 ohm in series with driver outputs -> GATE
# ---------------------------------------------------------------
r_gate = Part("test", "R", value="100", footprint="test:R_0805")

u1[2] += r_gate[1]    # OUTH -> gate resistor (turn-on path)
u1[3] += r_gate[1]    # OUTL -> gate resistor (turn-off path)
r_gate[2] += gate     # gate resistor -> GATE output net

# ---------------------------------------------------------------
# Decoupling: 100 nF between VDD and GND, adjacent to driver
# ---------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc
c1[2] += gnd

ERC()
