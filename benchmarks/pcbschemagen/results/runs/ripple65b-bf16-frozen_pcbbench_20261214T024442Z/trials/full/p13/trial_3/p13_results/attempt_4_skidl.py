from skidl import *

# Nets
pwm  = Net("PWM")
vcc  = Net("VCC")
gate = Net("GATE")
gnd  = Net("GND")

# Series gate resistor (E24 standard value) - define BEFORE use
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate = R_0805(value="1k")

# Decoupling capacitor for the driver IC (100 nF between VDD and GND)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")

# Gate driver (UCC27511, 6 pins: VDD, OUTH, OUTL, GND, IN-, IN+)
drv = Part("test", "UCC27511", footprint="test:UCC27511")
drv[1] += vcc        # VDD  -> 12 V supply
drv[2] += r_gate[1]  # OUTH -> gate resistor
drv[3] += gnd        # OUTL -> ground (active pull-down)
drv[4] += gnd        # GND
drv[5] += gnd        # IN-  -> ground reference for logic input
drv[6] += pwm        # IN+  -> PWM logic input

# Gate resistor -> GATE output node
r_gate[2] += gate

# Decoupling cap between VDD and GND
c1[1] += vcc
c1[2] += gnd

ERC()
