from skidl import *

# Define nets
vin     = Net("VIN")
viso_p  = Net("VISO+")
viso_n  = Net("VISO-")
gnd     = Net("GND")
gnd_iso = Net("GND_ISO")

# Isolated DC-DC converter (MGJ2D121505SC)
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin      # +VIN (Primary +12V)
u1[2] += gnd      # -VIN (Primary GND)
u1[5] += viso_n   # -VOUT (Secondary -9V)
u1[6] += gnd_iso  # 0V (Isolated GND)
u1[7] += viso_p   # +VOUT (Secondary +15V)

# Decoupling capacitors (100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")  # Primary input decoupling
c2 = C_0805(value="100nF")  # +15V output decoupling
c3 = C_0805(value="100nF")  # -9V output decoupling

c1[1] += vin
c1[2] += gnd

c2[1] += viso_p
c2[2] += gnd_iso

c3[1] += viso_n
c3[2] += gnd_iso

ERC()
