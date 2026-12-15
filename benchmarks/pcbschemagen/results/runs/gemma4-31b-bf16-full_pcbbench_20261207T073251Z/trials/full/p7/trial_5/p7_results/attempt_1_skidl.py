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
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Primary Side Connections
u1[1] += vin
u1[2] += gnd_pri

# Secondary Side Connections
u1[7] += viso_plus   # +VOUT
u1[6] += gnd_sec     # 0V (Reference)
u1[5] += viso_minus  # -VOUT

# Primary Side Decoupling
cin_bulk = C_0805(value="10uF")
cin_dec = C_0805(value="100nF")
cin_bulk[1] += vin
cin_bulk[2] += gnd_pri
cin_dec[1] += vin
cin_dec[2] += gnd_pri

# Secondary Side Positive Rail Decoupling (VISO+ to GND_SEC)
cout_plus_bulk = C_0805(value="10uF")
cout_plus_dec = C_0805(value="100nF")
cout_plus_bulk[1] += viso_plus
cout_plus_bulk[2] += gnd_sec
cout_plus_dec[1] += viso_plus
cout_plus_dec[2] += gnd_sec

# Secondary Side Negative Rail Decoupling (VISO- to GND_SEC)
# Note: Capacitor polarity for negative rail is VISO- (lower potential) to GND_SEC
cout_minus_bulk = C_0805(value="10uF")
cout_minus_dec = C_0805(value="100nF")
cout_minus_bulk[1] += gnd_sec
cout_minus_bulk[2] += viso_minus
cout_minus_dec[1] += gnd_sec
cout_minus_dec[2] += viso_minus

ERC()
