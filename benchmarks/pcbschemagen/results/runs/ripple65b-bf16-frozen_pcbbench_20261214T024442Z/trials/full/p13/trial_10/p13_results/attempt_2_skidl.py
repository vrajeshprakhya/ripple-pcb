from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vcc  = Net("VCC")     # Gate-drive supply (12 V)
pwm  = Net("PWM")     # Logic-level PWM input (0-9 V swing)
gnd  = Net("GND")     # Ground
gate = Net("GATE")    # Gate driver output (0 -> 12 V)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate resistors (defined before use)
# ------------------------------------------------------------------
r_gate = R_0805(value="100")     # Series gate resistor (switching speed control)
r_pd   = R_0805(value="10k")     # Gate pull-down (keeps MOSFET off at startup)

# ------------------------------------------------------------------
# Low-side gate driver
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc            # VDD  -> 12 V gate-drive supply
u1[2] += r_gate[1]      # OUTH -> series gate resistor -> GATE
u1[3] += NC             # OUTL unused (low-side stage only)
u1[4] += gnd            # GND
u1[5] += gnd            # IN-  tied to GND for single-ended logic input
u1[6] += pwm            # IN+  <- PWM logic input

# ------------------------------------------------------------------
# Gate output network
# ------------------------------------------------------------------
r_gate[2] += gate       # Gate resistor -> GATE net
r_pd[1]   += gate       # Pull-down from GATE
r_pd[2]   += gnd        # ...to GND

# ------------------------------------------------------------------
# Decoupling
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
