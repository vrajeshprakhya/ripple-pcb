from skidl import *

# Define nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
viso_p = Net("VISO+")
viso_n = Net("VISO-")
gnd_iso = Net("GND_ISO")

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin       # +VIN (primary positive input)
u1[2] += gnd_pri   # -VIN (primary negative input)
u1[5] += viso_n    # -VOUT (secondary negative output)
u1[6] += gnd_iso   # 0V (secondary isolated ground reference)
u1[7] += viso_p    # +VOUT (secondary positive output)

# Decoupling capacitors
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vin
c1[2] += gnd_pri

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += viso_p
c2[2] += gnd_iso

c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += viso_n
c3[2] += gnd_iso

ERC()
