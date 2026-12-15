from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r_pullup = R_0805(value="10k")      # Pull-up resistor
r_ntc = R_0805(value="10k")        # NTC Thermistor (nominal 10k)
r_filter = R_0805(value="1k")      # Low pass filter resistor
c_filter = C_0805(value="100nF")   # Low pass filter capacitor

# Internal node for the divider output
divider_out = Net("DIVIDER_OUT")

# Voltage Divider Connection
vdd += r_pullup[1]
r_pullup[2] += divider_out
divider_out += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connection
divider_out += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
