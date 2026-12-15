from skidl import *

# Define nets (signals, power rails, ground)
vin       = Net("VIN")
viso_pos  = Net("VISO+")
viso_neg  = Net("VISO-")
gnd_pri   = Net("GND_PRI")
gnd_sec   = Net("GND_SEC")

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin          # Primary +VIN
u1[2] += gnd_pri      # Primary -VIN
u1[5] += viso_neg     # Secondary -VOUT (-9V)
u1[6] += gnd_sec      # Secondary 0V (isolated ground reference)
u1[7] += viso_pos     # Secondary +VOUT (+15V)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling capacitors (100nF)
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")

# Primary input decoupling: +VIN to -VIN
c1[1] += u1[1]
c1[2] += u1[2]

# Secondary +VOUT decoupling: +15V to 0V
c2[1] += u1[7]
c2[2] += u1[6]

# Secondary -VOUT decoupling: -9V to 0V
c3[1] += u1[5]
c3[2] += u1[6]

ERC()
