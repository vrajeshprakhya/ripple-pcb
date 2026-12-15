from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Instantiate the LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT
u1[4] += vout     # OUTPUT_2

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 100 nF decoupling capacitor between VDD (pin 3) and GND (pin 1)
c_dec = C_0805(value="100nF")
c_dec[1] += u1[3]
c_dec[2] += u1[1]

# 10 uF input bulk capacitor between VIN and GND
c_in = C_0805(value="10uF")
c_in[1] += vin
c_in[2] += gnd

# 10 uF output capacitor between VOUT and GND
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
