from skidl import *

# ---------- Nets ----------
xin   = Net("XIN")
xout  = Net("XOUT")
gnd   = Net("GND")
xtal  = Net("XTAL")   # internal crystal node

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Components ----------
# Load capacitors for 8 MHz crystal (8 pF each, matching crystal spec)
c1 = C_0805(value="8pF")
c2 = C_0805(value="8pF")

# Series damping resistor for MCU clock input
r1 = R_0805(value="100")

# ---------- Connections ----------
# Load capacitor C1: XIN to GND
c1[1] += xin
c1[2] += gnd

# Load capacitor C2: XOUT to GND
c2[1] += xout
c2[2] += gnd

# Damping resistor R1: XIN to crystal node
r1[1] += xin
r1[2] += xtal

# Crystal connection: crystal node to XOUT (closes Pierce feedback loop)
xtal += xout

ERC()
