from skidl import *

# Define nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# Instantiate REF3033 voltage reference
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin      # IN
u1[2] += vref     # OUT
u1[3] += gnd      # GND

# Capacitor template for multiple instances
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling and filtering
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output decoupling and filtering
c3 = C_0805(value="100nF")
c3[1] += vref
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vref
c4[2] += gnd

ERC()
