from skidl import *

# Define nets
LINE_IN      = Net("LINE_IN")
ISNS_ISO     = Net("ISNS_ISO")
LINE_RETURN  = Net("LINE_RETURN")
VDD_3V3      = Net("VDD_3V3")
GND_ISO      = Net("GND_ISO")
VREF_ISO     = Net("VREF_ISO")

# Passive template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling capacitor for the IC
c1 = C_0805(value="100nF")

# Isolated Hall-effect current sensor
u1 = Part("test", "ACS37010", footprint="test:ACS37010")

# Connect current path (primary side)
u1[1] += LINE_IN          # IP+
u1[4] += LINE_RETURN      # IP-

# Connect isolated output side
u1[5] += GND_ISO          # GND
u1[6] += VREF_ISO         # VREF
u1[7] += ISNS_ISO         # VOUT
u1[8] += VDD_3V3          # VDD

# Decoupling between VDD and GND
c1[1] += VDD_3V3
c1[2] += GND_ISO

ERC()
