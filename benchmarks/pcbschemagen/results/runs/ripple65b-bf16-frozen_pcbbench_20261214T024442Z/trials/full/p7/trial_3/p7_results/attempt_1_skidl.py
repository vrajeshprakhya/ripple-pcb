from skidl import *

# Define nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
gnd_sec = Net("GND_SEC")

# Isolated DC-DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin          # +VIN (12V input)
u1[2] += gnd_pri      # -VIN (primary ground)
u1[7] += viso_pos     # +VOUT (15V output)
u1[5] += viso_neg     # -VOUT (-9V output)
u1[6] += gnd_sec      # 0V (isolated ground)

# Primary-side decoupling (100nF between VDD and GND)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary-side output stabilization capacitors
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

c3 = C_0805(value="100nF")
c3[1] += viso_neg
c3[2] += gnd_sec

ERC()
