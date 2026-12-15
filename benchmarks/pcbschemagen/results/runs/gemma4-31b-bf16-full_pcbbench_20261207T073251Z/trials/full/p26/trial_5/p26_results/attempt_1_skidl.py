from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r_pullup = R_0805(value="10k")
r_ntc = R_0805(value="10k") # Representing the NTC thermistor
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

# Intermediate node for the divider output
divider_out = Net("DIVIDER_OUT")

# Voltage Divider: VDD -> R_pullup -> R_ntc -> GND
vdd += r_pullup[1]
r_pullup[2] += divider_out
divider_out += r_ntc[1]
r_ntc[2] += gnd

# RC Filter: divider_out -> R_filter -> TEMP_ADC -> C_filter -> GND
divider_out += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
