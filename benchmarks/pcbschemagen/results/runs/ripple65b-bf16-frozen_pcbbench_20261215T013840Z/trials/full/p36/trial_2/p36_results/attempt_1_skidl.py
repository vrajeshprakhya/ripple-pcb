from skidl import *

# --- Nets ---------------------------------------------------------------
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# --- Part templates -----------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Instances ----------------------------------------------------------
# Crystal resonant element (series inductance of the 8 MHz crystal)
xtal = L_0805()

# Series damping resistor on the XIN pin
r1 = R_0805(value="1k")

# Load capacitors from XIN and XOUT to GND
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# --- Connections --------------------------------------------------------
# Pierce topology:  XIN --[R1]-- crystal -- XOUT
xin  += r1[1]
r1[2] += xtal[1]
xtal[2] += xout

# Load capacitors to ground
c1[1] += xin
c1[2] += gnd

c2[1] += xout
c2[2] += gnd

ERC()
