from skidl import *

# Nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# Voltage reference IC: REF3033 (SOT-23-3)
# Pin 1 = IN, Pin 2 = OUT, Pin 3 = GND
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin
u1[2] += vref
u1[3] += gnd

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling: 100nF from VIN to GND at the IN pin
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Output decoupling: 100nF from VREF to GND at the OUT pin
c2 = C_0805(value="100nF")
c2[1] += vref
c2[2] += gnd

# Output bulk/filtering: 1uF from VREF to GND
c3 = C_0805(value="1uF")
c3[1] += vref
c3[2] += gnd

ERC()
