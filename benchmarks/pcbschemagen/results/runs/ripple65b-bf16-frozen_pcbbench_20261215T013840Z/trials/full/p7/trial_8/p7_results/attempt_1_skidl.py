from skidl import *

# Define nets
vin = Net("VIN")
viso_p = Net("VISO+")
viso_n = Net("VISO-")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")  # isolated secondary ground (0V)

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin       # +VIN
u1[2] += gnd_pri   # -VIN
u1[5] += viso_n    # -VOUT
u1[6] += gnd_sec   # 0V
u1[7] += viso_p    # +VOUT

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling and bulk
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd_pri

# +VOUT decoupling and bulk
c3 = C_0805(value="100nF")
c3[1] += viso_p
c3[2] += gnd_sec

c4 = C_0805(value="10uF")
c4[1] += viso_p
c4[2] += gnd_sec

# -VOUT decoupling and bulk
c5 = C_0805(value="100nF")
c5[1] += viso_n
c5[2] += gnd_sec

c6 = C_0805(value="10uF")
c6[1] += viso_n
c6[2] += gnd_sec

ERC()
