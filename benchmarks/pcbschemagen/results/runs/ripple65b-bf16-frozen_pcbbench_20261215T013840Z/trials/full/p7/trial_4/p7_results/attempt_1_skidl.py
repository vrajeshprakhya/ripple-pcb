from skidl import *

# Define nets
vin = Net("VIN")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Instantiate isolated DC-DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin       # +VIN (12V input)
u1[2] += gnd_pri   # -VIN (primary ground)
u1[7] += viso_pos  # +VOUT (15V output)
u1[6] += gnd_sec   # 0V (isolated ground)
u1[5] += viso_neg  # -VOUT (-9V output)

# Capacitor template for 0805 package
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Secondary-side decoupling capacitor
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_sec

ERC()
