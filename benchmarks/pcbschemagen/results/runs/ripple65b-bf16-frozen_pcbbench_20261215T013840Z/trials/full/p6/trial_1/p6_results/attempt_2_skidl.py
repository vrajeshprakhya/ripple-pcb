from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
sw   = Net("SW")
fb   = Net("FB")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd
u1[2] += sw
u1[3] += vin
u1[4] += fb
u1[5] += NC          # EN left floating -> enabled
u1[6] += Net("BOOT") # BOOT node for bootstrap cap

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Resistors
r1 = R_0805(value="30k")   # VOUT to FB
r2 = R_0805(value="10k")   # FB to GND

# Capacitors
c_vin   = C_0805(value="100nF")  # VIN decoupling
c_vin2  = C_0805(value="10uF")   # VIN bulk
c_out   = C_0805(value="10uF")   # VOUT filtering
c_boot  = C_0805(value="100nF")  # BOOT to SW

# Inductor
l1 = L_0805(value="10uH")

# Connections
# Bootstrap: BOOT (pin 6) to SW (pin 2)
c_boot[1] += u1[6]
c_boot[2] += u1[2]

# Input capacitors
c_vin[1]  += vin
c_vin[2]  += gnd
c_vin2[1] += vin
c_vin2[2] += gnd

# Output capacitor
c_out[1] += vout
c_out[2] += gnd

# Inductor: SW to VOUT
l1[1] += sw
l1[2] += vout

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

ERC()
