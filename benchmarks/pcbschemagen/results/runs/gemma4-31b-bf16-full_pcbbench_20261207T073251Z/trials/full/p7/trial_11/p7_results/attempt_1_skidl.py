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
u1[1] += vin       # +VIN
u1[2] += gnd_pri   # -VIN

# Secondary Side Connections
u1[7] += viso_plus  # +VOUT
u1[6] += gnd_sec    # 0V
u1[5] += viso_minus # -VOUT

# Primary Side Decoupling
c_in = C_0805(value="100nF")
c_in[1] += vin
c_in[2] += gnd_pri

# Secondary Side Decoupling and Bulk Capacitance
# Positive Rail
c_pos_dec = C_0805(value="100nF")
c_pos_dec[1] += viso_plus
c_pos_dec[2] += gnd_sec

c_pos_bulk = C_0805(value="10uF")
c_pos_bulk[1] += viso_plus
c_pos_bulk[2] += gnd_sec

# Negative Rail
c_neg_dec = C_0805(value="100nF")
c_neg_dec[1] += viso_minus
c_neg_dec[2] += gnd_sec

c_neg_bulk = C_0805(value="10uF")
c_neg_bulk[1] += viso_minus
c_neg_bulk[2] += gnd_sec

ERC()
