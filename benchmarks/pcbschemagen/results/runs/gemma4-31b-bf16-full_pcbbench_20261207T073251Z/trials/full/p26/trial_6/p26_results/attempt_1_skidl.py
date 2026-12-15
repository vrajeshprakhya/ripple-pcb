from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense_raw = Net("SENSE_RAW")
temp_adc = Net("TEMP_ADC")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
r_pullup = R_0805(value="10k")
r_ntc = R_0805(value="10k") # NTC Thermistor modeled as resistor
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

# Voltage Divider Connection
vdd += r_pullup[1]
r_pullup[2] += sense_raw
sense_raw += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connection
sense_raw += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
