from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vcc  = Net("VCC")      # Gate driver supply (12 V nominal)
pwm  = Net("PWM")      # Logic-level PWM input
gate = Net("GATE")     # Gate drive output
gnd  = Net("GND")      # Ground

# ---------------------------------------------------------------
# Passives
# ---------------------------------------------------------------
# Series gate resistor (driver output -> MOSFET gate)
r_gate = Part("test", "R", value="10", footprint="test:R_0805")

# Gate pull-down (keeps MOSFET off when PWM inactive / power-up)
r_pd = Part("test", "R", value="10k", footprint="test:R_0805")

# Decoupling capacitor for the gate driver
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")

# ---------------------------------------------------------------
# Low-side non-isolated gate driver
# ---------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc            # VDD  (12 V supply)
u1[2] += r_gate[1]      # OUTH -> series gate resistor
u1[3] += NC             # OUTL (unused, low-side only)
u1[4] += gnd            # GND
u1[5] += gnd            # IN-  (single-ended input reference)
u1[6] += pwm            # IN+  (logic-level PWM input)

# ---------------------------------------------------------------
# Connections
# ---------------------------------------------------------------
# Gate resistor from driver output to GATE node
r_gate[2] += gate

# Gate pull-down
r_pd[1] += gate
r_pd[2] += gnd

# Driver decoupling
c1[1] += vcc
c1[2] += gnd

ERC()
