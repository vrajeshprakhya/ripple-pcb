from skidl import *

# Nets
vin      = Net("VIN")
gnd      = Net("GND")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
gnd_iso  = Net("GND_ISO")

# Isolated DC-DC converter (MGJ2D121505SC)
# Pin 1: +VIN (Primary +VIN)
# Pin 2: -VIN (Primary -VIN)
# Pin 5: -VOUT (Secondary -VOUT)
# Pin 6: 0V   (Secondary 0V / isolated ground)
# Pin 7: +VOUT (Secondary +VOUT)
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin       # Primary +VIN
u1[2] += gnd       # Primary -VIN
u1[5] += viso_neg  # Secondary -VOUT  -> VISO-
u1[6] += gnd_iso   # Secondary 0V     -> isolated ground
u1[7] += viso_pos  # Secondary +VOUT  -> VISO+

# Decoupling capacitors (100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling: VIN to GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Secondary-side decoupling: VISO+ to isolated ground
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += gnd_iso

ERC()
