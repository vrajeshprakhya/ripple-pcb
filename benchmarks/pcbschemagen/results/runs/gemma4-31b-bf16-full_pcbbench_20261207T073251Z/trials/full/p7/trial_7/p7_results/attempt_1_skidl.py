from skidl import *

# Define Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
viso_plus = Net("VISO+")
viso_minus = Net("VISO-")
gnd_sec = Net("GND_SEC")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Isolated DC-DC Converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Primary Side Connections
u1[1] += vin        # +VIN
u1[2] += gnd_pri    # -VIN

# Secondary Side Connections
u1[7] += viso_plus  # +VOUT
u1[6] += gnd_sec    # 0V (Secondary Ground)
u1[5] += viso_minus  # -VOUT

# Primary Side Decoupling
cin1 = C_0805(value="10uF")
cin2 = C_0805(value="100nF")
cin1[1] += vin
cin1[2] += gnd_pri
cin2[1] += vin
cin2[2] += gnd_pri

# Secondary Side Decoupling - Positive Rail
cout_p1 = C_0805(value="10uF")
cout_p2 = C_0805(value="100nF")
cout_p1[1] += viso_plus
cout_p1[2] += gnd_sec
cout_p2[1] += viso_plus
cout_p2[2] += gnd_sec

# Secondary Side Decoupling - Negative Rail
cout_n1 = C_0805(value="10uF")
cout_n2 = C_0805(value="100nF")
cout_n1[1] += gnd_sec
cout_n1[2] += viso_minus
cout_n2[1] += gnd_sec
cout_n2[2] += viso_minus

ERC()
