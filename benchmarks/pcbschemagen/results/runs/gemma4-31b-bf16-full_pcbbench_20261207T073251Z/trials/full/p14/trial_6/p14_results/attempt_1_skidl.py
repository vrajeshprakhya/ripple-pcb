from skidl import *

# Define nets
vcc = Net("VCC")
gnd = Net("GND")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
ho_out = Net("HO")
lo_out = Net("LO")
vb_out = Net("VB")
vs_out = Net("VS")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27211", footprint="test:UCC27211")

# Power and Ground
u1[1] += vcc       # VDD
u1[7] += gnd       # VSS

# Decoupling capacitor for VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Logic Inputs
u1[5] += pwm_h     # HI
u1[6] += pwm_l     # LI

# Bootstrap Circuitry
# VB is the bootstrap supply pin, VS is the source/switch node pin
u1[2] += vb_out    # HB
u1[4] += vs_out    # HS

# Bootstrap Capacitor (between HB and HS)
c_boot = C_0805(value="1uF")
c_boot[1] += vb_out
c_boot[2] += vs_out

# High-side output with gate resistor
r_ho = R_0805(value="10")
u1[3] += r_ho[1]   # HO pin -> Resistor
r_ho[2] += ho_out  # Resistor -> HO output node

# Low-side output with gate resistor
r_lo = R_0805(value="10")
u1[8] += r_lo[1]   # LO pin -> Resistor
r_lo[2] += lo_out  # Resistor -> LO output node

ERC()
