from skidl import *

# Define nets
vin = Net("VIN")            # Primary input (12V)
gnd = Net("GND")            # Primary ground
viso_pos = Net("VISO+")     # Isolated positive rail (+15V)
viso_neg = Net("VISO-")     # Isolated negative rail (-9V)
viso_gnd = Net("VISO_GND")  # Isolated reference ground (0V)

# Isolated DC/DC converter
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin        # +VIN
u1[2] += gnd        # -VIN
u1[5] += viso_neg   # -VOUT
u1[6] += viso_gnd   # 0V
u1[7] += viso_pos   # +VOUT

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling capacitor (100nF between VIN and GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Secondary-side decoupling capacitor (100nF between +VOUT and 0V)
c2 = C_0805(value="100nF")
c2[1] += viso_pos
c2[2] += viso_gnd

ERC()
