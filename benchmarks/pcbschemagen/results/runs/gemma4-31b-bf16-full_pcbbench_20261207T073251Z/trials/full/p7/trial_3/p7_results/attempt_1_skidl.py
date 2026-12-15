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
u1[7] += viso_plus   # +VOUT -> VISO+
u1[6] += gnd_sec     # 0V -> GND_SEC
u1[5] += viso_minus  # -VOUT -> VISO-

# Input Decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd_pri

# Secondary Side Decoupling - Positive Rail
c_plus_bulk = C_0805(value="10uF")
c_plus_bulk[1] += viso_plus
c_plus_bulk[2] += gnd_sec

c_plus_dec = C_0805(value="100nF")
c_plus_dec[1] += viso_plus
c_plus_dec[2] += gnd_sec

# Secondary Side Decoupling - Negative Rail
c_minus_bulk = C_0805(value="10uF")
c_minus_bulk[1] += gnd_sec
c_minus_bulk[2] += viso_minus

c_minus_dec = C_0805(value="100nF")
c_minus_dec[1] += gnd_sec
c_minus_dec[2] += viso_minus

# IC Decoupling (General rule: 100nF between VDD and GND)
# For this specific isolated module, the internal regulation is handled, 
# but we add a small cap on the primary side for stability.
c_u1_dec = C_0805(value="100nF")
c_u1_dec[1] += vin
c_u1_dec[2] += gnd_pri

ERC()
