from skidl import *

# Define nets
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
u1[7] += viso_plus  # +VOUT (+15V)
u1[6] += gnd_sec    # 0V (Secondary Ground)
u1[5] += viso_minus # -VOUT (-9V)

# Decoupling Capacitors
# Primary side decoupling
c_in_bulk = C_0805(value="10uF")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri

c_in_dec = C_0805(value="100nF")
c_in_dec[1] += vin
c_in_dec[2] += gnd_pri

# Secondary side decoupling (Positive Rail)
c_out_p_bulk = C_0805(value="10uF")
c_out_p_bulk[1] += viso_plus
c_out_p_bulk[2] += gnd_sec

c_out_p_dec = C_0805(value="100nF")
c_out_p_dec[1] += viso_plus
c_out_p_dec[2] += gnd_sec

# Secondary side decoupling (Negative Rail)
c_out_n_bulk = C_0805(value="10uF")
c_out_n_bulk[1] += gnd_sec
c_out_n_bulk[2] += viso_minus

c_out_n_dec = C_0805(value="100nF")
c_out_n_dec[1] += gnd_sec
c_out_n_dec[2] += viso_minus

ERC()
