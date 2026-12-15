from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # 12 V supply for the gate driver
gate = Net("GATE")    # Gate drive output (12 V swing)
gnd  = Net("GND")     # Ground

# ------------------------------------------------------------------
# Instantiate all parts FIRST (before any pin connections)
# ------------------------------------------------------------------

# UCC27511 - Low-side non-isolated gate driver
#   Pin 1: VDD   Pin 2: OUTH   Pin 3: OUTL
#   Pin 4: GND   Pin 5: IN-    Pin 6: IN+
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Gate resistor: 10 ohm, series between driver output and gate
r1 = Part("test", "R", value="10", footprint="test:R_0805")

# Decoupling: 100 nF across driver VDD and GND
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------

# Driver power and logic inputs
u1[1] += vcc          # VDD  -> 12 V supply
u1[4] += gnd          # GND
u1[5] += gnd          # IN-  -> logic reference (ground)
u1[6] += pwm          # IN+  -> logic-level PWM input

# Gate drive path: driver OUTH -> gate resistor -> GATE node
u1[2] += r1[1]        # OUTH -> gate resistor (series)
r1[2] += gate         # Gate resistor -> GATE output node

# Active pull-down on OUTL
u1[3] += gnd          # OUTL -> active pull-down to ground

# Decoupling capacitor across driver supply
c1[1] += vcc
c1[2] += gnd

ERC()
