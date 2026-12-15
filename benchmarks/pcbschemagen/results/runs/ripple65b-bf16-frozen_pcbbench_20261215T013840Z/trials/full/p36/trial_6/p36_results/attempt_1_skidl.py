from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# ---------------------------------------------------------------
# Passive templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# Load capacitors for 8 MHz crystal (22 pF each)
# ---------------------------------------------------------------
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# ---------------------------------------------------------------
# Series damping resistor (1 kOhm)
# ---------------------------------------------------------------
r1 = R_0805(value="1k")

# ---------------------------------------------------------------
# Connections
# ---------------------------------------------------------------
# Load capacitor on XIN
c1[1] += xin
c1[2] += gnd

# Load capacitor on XOUT
c2[1] += xout
c2[2] += gnd

# Series damping resistor between XIN and XOUT (in series with crystal)
r1[1] += xin
r1[2] += xout

ERC()
