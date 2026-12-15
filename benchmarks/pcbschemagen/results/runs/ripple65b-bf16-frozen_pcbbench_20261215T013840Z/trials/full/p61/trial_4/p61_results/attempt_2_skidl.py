from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# P-MOSFET for reverse polarity protection
q1 = Part("test", "P-MOSFET", footprint="test:P-MOSFET")

# TVS diode for transient protection
tvs1 = Part("test", "TVS", value="SMAJ15A", footprint="test:D_SMA")

# Gate voltage divider resistors
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")

# LED indicator and series resistor
led1 = Part("test", "LED", footprint="test:LED_0805")
r3 = Part("test", "R", value="1k", footprint="test:R_0805")

# Decoupling capacitors
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2 = Part("test", "C", value="10uF", footprint="test:C_0805")

# Connections
# P-MOSFET: drain to VIN, source to VOUT, gate to divider
vin += q1[3]          # Drain
vout += q1[2]         # Source
q1[1] += r1[1]        # Gate to R1
r1[2] += vout         # R1 other end to VOUT
r2[1] += q1[1]        # R2 to gate
r2[2] += gnd          # R2 other end to GND

# TVS protection
tvs1[1] += vin
tvs1[2] += gnd

# LED indicator
vout += led1[1]       # Anode to VOUT
led1[2] += r3[1]      # Cathode to R3
r3[2] += gnd          # R3 to GND

# Decoupling
vout += c1[1]
c1[2] += gnd
vout += c2[1]
c2[2] += gnd

ERC()
