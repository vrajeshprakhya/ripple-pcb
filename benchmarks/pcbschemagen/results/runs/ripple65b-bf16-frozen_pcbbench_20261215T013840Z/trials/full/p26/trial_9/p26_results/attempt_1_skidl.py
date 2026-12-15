from skidl import *

# Nets
vin     = Net("VDD")
gnd     = Net("GND")
temp_adc = Net("TEMP_ADC")
therm   = Net("THERM")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# R1: pull-up resistor from VDD to thermistor junction
r1 = R_0805(value="10k")
r1[1] += vin
r1[2] += therm

# NTC thermistor (generic R placeholder, 10k at 25C) from junction to GND
ntc = R_0805(value="10k")
ntc[1] += therm
ntc[2] += gnd

# R2: series resistor for RC filter, junction to ADC input
r2 = R_0805(value="1k")
r2[1] += therm
r2[2] += temp_adc

# C1: filter capacitor from ADC input to GND
c1 = C_0805(value="100nF")
c1[1] += temp_adc
c1[2] += gnd

ERC()
