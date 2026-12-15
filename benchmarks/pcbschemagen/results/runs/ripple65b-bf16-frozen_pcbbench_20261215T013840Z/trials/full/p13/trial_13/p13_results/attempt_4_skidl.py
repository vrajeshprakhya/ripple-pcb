from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm  = Net("PWM")     # Logic-level PWM input
vcc  = Net("VCC")     # Driver supply (12 V for 12 V gate drive)
gate = Net("GATE")    # Output node (MOSFET gate drive)
gnd  = Net("GND")     # Ground

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Series gate resistor (driver OUTH -> GATE)
# ------------------------------------------------------------------
r_gate = R_0805(value="100")

# ------------------------------------------------------------------
# Gate pull-down resistor (GATE -> GND), holds gate off at startup
# ------------------------------------------------------------------
r_pd = R_0805(value="10k")

# ------------------------------------------------------------------
# Decoupling capacitor for driver VDD (100 nF, VDD <-> GND)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")

# ------------------------------------------------------------------
# UCC27511 - Low-side non-isolated gate driver
#   Pin 1: VDD   Pin 2: OUTH   Pin 3: OUTL
#   Pin 4: GND   Pin 5: IN-    Pin 6: IN+
# ------------------------------------------------------------------
u1 = Part("test", "UCC27511", footprint="test:UCC27511")
u1[1] += vcc          # VDD
u1[2] += r_gate[1]    # OUTH -> series gate resistor
u1[3] += NC           # OUTL unused (unidirectional low-side drive)
u1[4] += gnd          # GND
u1[5] += gnd          # IN- (logic reference)
u1[6] += pwm          # IN+ (logic-level PWM input)

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Gate resistor chain: driver OUTH -> r_gate -> GATE
r_gate[2] += gate

# Gate pull-down: GATE -> r_pd -> GND
r_pd[1] += gate
r_pd[2] += gnd

# Decoupling: VDD -> c1 -> GND
c1[1] += vcc
c1[2] += gnd

ERC()
