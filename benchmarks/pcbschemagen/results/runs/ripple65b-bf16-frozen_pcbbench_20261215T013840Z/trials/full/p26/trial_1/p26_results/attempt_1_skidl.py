from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Pull-up resistor (10k)
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r1[1] += vdd
r1[2] += temp_adc

# NTC thermistor (10k @ 25C, using generic R footprint)
ntc1 = Part("test", "R", value="10k", footprint="test:R_0805")
ntc1[1] += temp_adc
ntc1[2] += gnd

# RC filter capacitor (100nF)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += temp_adc
c1[2] += gnd

ERC()
