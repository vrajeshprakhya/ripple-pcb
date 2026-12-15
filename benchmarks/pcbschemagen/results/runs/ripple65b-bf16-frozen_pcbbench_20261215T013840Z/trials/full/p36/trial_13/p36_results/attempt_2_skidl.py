from skidl import *

# ---- Nets ----
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# ---- Passive Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Crystal (8 MHz) ----
x1 = Part("test", "CRYSTAL", value="8MHz", footprint="test:CRYSTAL_0805")
x1[1] += xin      # crystal terminal 1 to XIN side
x1[2] += xout     # crystal terminal 2 to XOUT

# ---- Load Capacitors ----
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# ---- Damping Resistor ----
r1 = R_0805(value="100")

# ---- Connections ----
# Damping resistor between XIN and crystal terminal 1
xin  += r1[1]
r1[2] += x1[1]

# Load cap C1: XIN to GND
xin  += c1[1]
c1[2] += gnd

# Load cap C2: XOUT to GND
xout += c2[1]
c2[2] += gnd

ERC()
