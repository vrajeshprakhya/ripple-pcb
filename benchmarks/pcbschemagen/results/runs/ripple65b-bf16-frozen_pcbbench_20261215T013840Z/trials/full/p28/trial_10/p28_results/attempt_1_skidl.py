from skidl import *

# Define nets
VINP = Net("VINP")
VINN = Net("VINN")
VREF = Net("VREF")
VDD = Net("VDD")
GND = Net("GND")
VOUT = Net("VOUT")

# Instantiate INA333 instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")

# Connect differential inputs
u1[3] += VINP   # +IN
u1[2] += VINN   # -IN

# Connect reference voltage for output biasing
u1[5] += VREF   # REF

# Connect power supply
u1[7] += VDD    # V+
u1[4] += GND    # V-

# Connect output
u1[6] += VOUT   # OUT

# Gain-setting resistor between pins 1 and 8 (Rg = 1k for gain ~101)
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
u1[1] += r1[1]
u1[8] += r1[2]

# Decoupling capacitor between VDD and GND
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += VDD
c1[2] += GND

ERC()
