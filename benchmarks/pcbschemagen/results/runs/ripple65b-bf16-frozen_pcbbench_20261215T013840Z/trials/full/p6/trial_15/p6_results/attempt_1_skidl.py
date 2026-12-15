from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# TPS54302 Buck Controller
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN (floating, defaults enabled)
u1[6] += boot         # BOOT

# Resistor Template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="47k")   # VOUT to FB
r2 = R_0805(value="15k")   # FB to GND

# Capacitor Template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF") # Input decoupling VIN-GND
c2 = C_0805(value="10uF")  # Input bulk VIN-GND
c3 = C_0805(value="100nF") # Output ceramic VOUT-GND
c4 = C_0805(value="10uF")  # Output bulk VOUT-GND
c5 = C_0805(value="100nF") # Bootstrap BOOT-SW

# Inductor Template
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
l1 = L_0805(value="10uH")  # SW to VOUT

# Diode Template
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")
d1 = D_BAT165()            # Anode to SW, Cathode to VOUT

# Connections: Feedback Divider
vout += r1[1]
r1[2] += fb
fb   += r2[1]
r2[2] += gnd

# Connections: Inductor
sw   += l1[1]
l1[2] += vout

# Connections: Diode (pin 2 = Anode, pin 1 = Cathode)
d1[2] += sw
d1[1] += vout

# Connections: Input Capacitors
c1[1] += vin
c1[2] += gnd
c2[1] += vin
c2[2] += gnd

# Connections: Output Capacitors
c3[1] += vout
c3[2] += gnd
c4[1] += vout
c4[2] += gnd

# Connections: Bootstrap Capacitor
c5[1] += boot
c5[2] += sw

ERC()
