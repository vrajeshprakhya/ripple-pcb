from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin        # VIN
u1[4] += fb         # FB
u1[5] += NC         # EN floating (defaults to enabled)
u1[6] += boot       # BOOT

# Inductor (buck switching element)
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Feedback divider resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="47k")   # VOUT to FB
r2 = R_0805(value="15k")   # FB to GND
vout += r1[1]
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling (also satisfies IC 100nF decoupling rule)
c_in = C_0805(value="100nF")
c_in[1] += vin
c_in[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Output filtering capacitors
c_out1 = C_0805(value="100nF")
c_out1[1] += vout
c_out1[2] += gnd

c_out2 = C_0805(value="10uF")
c_out2[1] += vout
c_out2[2] += gnd

ERC()
