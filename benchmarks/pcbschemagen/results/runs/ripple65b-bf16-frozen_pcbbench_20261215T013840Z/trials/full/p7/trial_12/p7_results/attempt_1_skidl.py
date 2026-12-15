from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
viso_pos = Net("VISO+")
gnd_sec = Net("GND_SEC")
viso_neg = Net("VISO-")

# Isolated DC/DC converter (12V in -> +15V / 0V / -9V out)
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin          # +VIN
u1[2] += gnd_pri      # -VIN
u1[5] += viso_neg     # -VOUT (-9V)
u1[6] += gnd_sec      # 0V (isolated ground)
u1[7] += viso_pos     # +VOUT (+15V)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary side input decoupling
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd_pri

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd_pri

# Secondary side +VOUT decoupling
c3 = C_0805(value="100nF")
c3[1] += viso_pos
c3[2] += gnd_sec

c4 = C_0805(value="10uF")
c4[1] += viso_pos
c4[2] += gnd_sec

# Secondary side -VOUT decoupling
c5 = C_0805(value="100nF")
c5[1] += viso_neg
c5[2] += gnd_sec

c6 = C_0805(value="10uF")
c6[1] += viso_neg
c6[2] += gnd_sec

ERC()
