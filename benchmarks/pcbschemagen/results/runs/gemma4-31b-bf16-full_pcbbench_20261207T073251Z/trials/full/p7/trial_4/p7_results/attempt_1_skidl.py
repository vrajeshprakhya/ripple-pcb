from skidl import *

# Define Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
viso_pos = Net("VISO+")
viso_neg = Net("VISO-")
gnd_sec = Net("GND_SEC")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Converter
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin
u1[2] += gnd_pri
u1[7] += viso_pos
u1[6] += gnd_sec
u1[5] += viso_neg

# Primary Side Decoupling
c_vin_bulk = C_0805(value="10uF")
c_vin_dec = C_0805(value="100nF")
c_vin_bulk[1] += vin
c_vin_bulk[2] += gnd_pri
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Secondary Side Decoupling (Positive Rail)
c_pos_bulk = C_0805(value="10uF")
c_pos_dec = C_0805(value="100nF")
c_pos_bulk[1] += viso_pos
c_pos_bulk[2] += gnd_sec
c_pos_dec[1] += viso_pos
c_pos_dec[2] += gnd_sec

# Secondary Side Decoupling (Negative Rail)
c_neg_bulk = C_0805(value="10uF")
c_neg_dec = C_0805(value="100nF")
c_neg_bulk[1] += gnd_sec
c_neg_bulk[2] += viso_neg
c_neg_dec[1] += gnd_sec
c_neg_dec[2] += viso_neg

ERC()
