from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# IC Connections
u1[1] += vin    # Pin 1: IN
u1[2] += vref   # Pin 2: OUT
u1[3] += gnd    # Pin 3: GND

# Decoupling and Filtering
# 100nF decoupling capacitor (Required for every IC)
c_decouple = C_0805(value="100nF")
c_decouple[1] += vin
c_decouple[2] += gnd

# 1uF Input filter capacitor
c_in = C_0805(value="1uF")
c_in[1] += vin
c_in[2] += gnd

# 1uF Output filter capacitor
c_out = C_0805(value="1uF")
c_out[1] += vref
c_out[2] += gnd

ERC()
