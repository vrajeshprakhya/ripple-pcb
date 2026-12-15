from skidl import *

# Nets
vdd      = Net("VDD")
gnd      = Net("GND")
temp_adc = Net("TEMP_ADC")
ntc_node = Net("NTC_NODE")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# R1: pull-up resistor from VDD to the NTC sense node
r1 = R_0805(value="10k")
r1[1] += vdd
r1[2] += ntc_node

# R2: NTC thermistor (10k at 25C) from sense node to GND
r2 = R_0805(value="10k")
r2[1] += ntc_node
r2[2] += gnd

# R3: series resistor isolating the ADC input from the divider
r3 = R_0805(value="10k")
r3[1] += ntc_node
r3[2] += temp_adc

# C1: RC filter capacitor from ADC input to GND
c1 = C_0805(value="100nF")
c1[1] += temp_adc
c1[2] += gnd

ERC()
