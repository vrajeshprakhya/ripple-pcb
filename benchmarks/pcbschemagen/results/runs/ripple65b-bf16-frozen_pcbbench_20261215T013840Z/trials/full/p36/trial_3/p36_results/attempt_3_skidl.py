from skidl import *

# ---- Nets -----------------------------------------------------------------
xin  = Net("XIN")     # MCU clock input pin (3.3V logic)
xout = Net("XOUT")    # MCU clock output/inverted pin (3.3V logic)
gnd  = Net("GND")     # Ground reference

# Intermediate node between the series damping resistor and crystal pin 1
xtal_in = Net("XTAL_IN")

# ---- 8 MHz crystal (two-terminal frequency-determining element) -----------
xtal = Part("test", "CRYSTAL", footprint="test:CRYSTAL")
xtal[1] += xtal_in    # pin 1 -> junction of R1 and C1
xtal[2] += xout       # pin 2 -> MCU XOUT

# ---- Series damping resistor (1 k) between XIN and crystal -----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1k")
r1[1] += xin          # pin 1 -> MCU XIN
r1[2] += xtal_in      # pin 2 -> crystal terminal 1

# ---- Load capacitors (22 pF each) from crystal terminals to GND -----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

c1[1] += xtal_in      # pin 1 -> crystal terminal 1 (XIN side)
c1[2] += gnd          # pin 2 -> GND

c2[1] += xout         # pin 1 -> crystal terminal 2 (XOUT side)
c2[2] += gnd          # pin 2 -> GND

ERC()
