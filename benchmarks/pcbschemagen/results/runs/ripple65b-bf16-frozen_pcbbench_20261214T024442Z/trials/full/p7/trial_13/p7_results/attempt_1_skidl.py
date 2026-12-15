from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
viso0 = Net("VISO0")

# Instantiate isolated DC-DC module
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin      # +VIN (12V)
u1[2] += gnd      # -VIN (primary ground)
u1[7] += viso_pos # +VOUT (15V)
u1[5] += viso_neg # -VOUT (-9V)
u1[6] += viso0    # 0V (isolated common)

# Primary-side decoupling
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vin
c1[2] += gnd

# Secondary-side decoupling: +VOUT to 0V
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += viso_pos
c2[2] += viso0

# Secondary-side decoupling: -VOUT to 0V
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += viso_neg
c3[2] += viso0

ERC()
