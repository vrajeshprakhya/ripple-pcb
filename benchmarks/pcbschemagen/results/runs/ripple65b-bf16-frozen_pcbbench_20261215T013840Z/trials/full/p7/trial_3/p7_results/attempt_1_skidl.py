from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
viso_p = Net("VISO+")
viso_n = Net("VISO-")
viso_gnd = Net("VISO_GND")

# Instantiate isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin      # +VIN
u1[2] += gnd      # -VIN
u1[5] += viso_n   # -VOUT
u1[6] += viso_gnd # 0V
u1[7] += viso_p   # +VOUT

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary side decoupling
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Secondary side decoupling (positive rail)
c2 = C_0805(value="100nF")
c2[1] += viso_p
c2[2] += viso_gnd

# Secondary side decoupling (negative rail)
c3 = C_0805(value="100nF")
c3[1] += viso_n
c3[2] += viso_gnd

ERC()
