from skidl import *

# Define Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC Instance
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# IC Connections
u1[3] += vin      # VIN
u1[1] += gnd      # GND
u1[2] += sw       # SW
u1[4] += fb       # FB
u1[5] += NC       # EN (Floating defaults to enabled)
u1[6] += boot     # BOOT

# Decoupling and Input Filter
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

cdec = C_0805(value="100nF")
cdec[1] += vin
cdec[2] += gnd

# Bootstrap Capacitor (BOOT to SW)
cboot = C_0805(value="100nF")
cboot[1] += boot
cboot[2] += sw

# Power Stage
l1 = L_0805(value="4.7uH")
l1[1] += sw
l1[2] += vout

cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

# Feedback Divider
# Vout = Vref * (1 + Rtop/Rbot). Vref approx 0.75V.
# 3.3 = 0.75 * (1 + 33k/10k) -> ~3.22V (Closest E24)
r_top = R_0805(value="33k")
r_bot = R_0805(value="10k")

vout += r_top[1]
r_top[2] += fb
fb += r_bot[1]
r_bot[2] += gnd

ERC()
