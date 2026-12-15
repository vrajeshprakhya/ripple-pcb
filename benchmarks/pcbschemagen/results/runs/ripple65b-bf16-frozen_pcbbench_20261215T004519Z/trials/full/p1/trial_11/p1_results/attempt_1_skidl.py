from skidl import *

# Nets
vin    = Net("VIN")
vsense = Net("VSENSE")
vdiv   = Net("VDIV")
gnd    = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Top resistor: 100k from VIN to VSENSE
r1 = R_0805(value="100k")
r1[1] += vin
r1[2] += vsense

# Bottom resistor: 4.7k + 1k = 5.7k from VSENSE to GND
r2a = R_0805(value="4.7k")
r2a[1] += vsense
r2a[2] += vdiv

r2b = R_0805(value="1k")
r2b[1] += vdiv
r2b[2] += gnd

# Filter capacitor: 100nF from VSENSE to GND
c1 = C_0805(value="100nF")
c1[1] += vsense
c1[2] += gnd

ERC()
