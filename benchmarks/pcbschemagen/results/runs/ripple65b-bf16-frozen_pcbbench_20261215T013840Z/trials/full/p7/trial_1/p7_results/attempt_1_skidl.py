from skidl import *

# Define nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin          # Primary +VIN
u1[2] += gnd_pri      # Primary -VIN
u1[5] += viso_neg     # Secondary -VOUT (-9V)
u1[6] += gnd_sec      # Secondary 0V (isolated ground)
u1[7] += viso_pos     # Secondary +VOUT (+15V)

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary side decoupling
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary +VOUT decoupling
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

# Secondary -VOUT decoupling
c3 = C_0805(value="100nF")
c3[1] += viso_neg
c3[2] += gnd_sec

ERC()
