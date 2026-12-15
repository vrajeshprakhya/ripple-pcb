from skidl import *

# Nets
vin = Net("VIN")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin          # +VIN (Primary +VIN)
u1[2] += gnd_pri      # -VIN (Primary -VIN)
u1[5] += viso_neg     # -VOUT (Secondary -VOUT)
u1[6] += gnd_sec      # 0V (Secondary 0V / isolated ground)
u1[7] += viso_pos     # +VOUT (Secondary +VOUT)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 100nF decoupling for IC primary side (VDD to GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

# Input bulk capacitor
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd_pri

# Output capacitors for +15V rail (VISO+)
c3 = C_0805(value="100nF")
c3[1] += viso_pos
c3[2] += gnd_sec

c4 = C_0805(value="10uF")
c4[1] += viso_pos
c4[2] += gnd_sec

# Output capacitors for -9V rail (VISO-)
c5 = C_0805(value="100nF")
c5[1] += viso_neg
c5[2] += gnd_sec

c6 = C_0805(value="10uF")
c6[1] += viso_neg
c6[2] += gnd_sec

ERC()
