from skidl import *

# ------------------------------------------------------------------
# Nets (interface nodes)
# ------------------------------------------------------------------
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# ------------------------------------------------------------------
# Part templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ------------------------------------------------------------------
# Crystal (8 MHz) modelled as a series L-C motional branch
#   Lm ~= 3.3 mH, Cm ~= 2.7 pF  (typical for an 8 MHz crystal)
# ------------------------------------------------------------------
l_crystal = L_0805(value="3.3mH")
c_crystal = C_0805(value="2.7pF")

# ------------------------------------------------------------------
# Load capacitors (22 pF each side -> ~11 pF effective load)
# ------------------------------------------------------------------
c1 = C_0805(value="22pF")   # XIN load capacitor
c2 = C_0805(value="22pF")   # XOUT load capacitor

# ------------------------------------------------------------------
# Series damping resistor (1 kOhm)
# ------------------------------------------------------------------
r_damp = R_0805(value="1k")

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# Crystal branch: XIN -> R_damp -> L -> C -> XOUT
xin       += r_damp[1]
r_damp[2] += l_crystal[1]
l_crystal[2] += c_crystal[1]
c_crystal[2] += xout

# Load capacitor from XIN to GND
xin  += c1[1]
c1[2] += gnd

# Load capacitor from XOUT to GND
xout += c2[1]
c2[2] += gnd

ERC()
