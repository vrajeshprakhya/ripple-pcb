from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
junction = Net("JUNCTION")

# Component templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1 = R_0805(value="10k")          # Pull-up resistor
ntc = R_0805(value="10k NTC")     # NTC thermistor (represented as R)
r2 = R_0805(value="10k")          # Series resistor for RC filter
c1 = C_0805(value="100nF")        # Filter capacitor

# Connections
vdd += r1[1]
r1[2] += junction
ntc[1] += junction
ntc[2] += gnd
junction += r2[1]
r2[2] += temp_adc
c1[1] += temp_adc
c1[2] += gnd

ERC()
