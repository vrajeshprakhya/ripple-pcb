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
u1[6] += gnd_sec     # 0V
u1[5] += viso_minus  # -VOUT

# Decoupling Capacitors
# Primary side decoupling (100nF as per IC rule + 10uF bulk)
c_in_bulk = C_0805(value="10uF")
c_in_dec = C_0805(value="100nF")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri
c_in_dec[1] += vin
c_in_dec[2] += gnd_pri

# Secondary side decoupling for VISO+
c_out_plus_bulk = C_0805(value="10uF")
c_out_plus_dec = C_0805(value="100nF")
c_out_plus_bulk[1] += viso_plus
c_out_plus_bulk[2] += gnd_sec
c_out_plus_dec[1] += viso_plus
c_out_plus_dec[2] += gnd_sec

# Secondary side decoupling for VISO-
c_out_minus_bulk = C_0805(value="10uF")
c_out_minus_dec = C_0805(value="100nF")
c_out_minus_bulk[1] += viso_minus
c_out_minus_bulk[2] += gnd_sec
c_out_minus_dec[1] += viso_minus
c_out_minus_dec[2] += gnd_sec

ERC()
