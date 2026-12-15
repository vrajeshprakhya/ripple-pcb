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

# Input Filtering (Primary)
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd_pri

# Output Filtering (Secondary)
# Decoupling for VISO+
cout_pos = C_0805(value="10uF")
cout_pos[1] += viso_plus
cout_pos[2] += gnd_sec

# Decoupling for VISO-
cout_neg = C_0805(value="10uF")
cout_neg[1] += gnd_sec
cout_neg[2] += viso_minus

# Decoupling capacitor for the IC itself (as per general rule for VDD/GND)
# The MGJ2D121505SC is a module, but we add 100nF for high-frequency noise
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vin
c_dec_pri[2] += gnd_pri

ERC()
