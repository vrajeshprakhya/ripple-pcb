from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
# Pull-up resistor for the NTC divider
r_pullup = R_0805(value="10k")

# The NTC Thermistor (represented as a resistor for the schematic)
r_ntc = R_0805(value="10k")

# RC Filter components
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

# Intermediate node between divider and filter
node_a = Net("DIVIDER_OUT")

# Voltage Divider Connections
vdd += r_pullup[1]
r_pullup[2] += node_a
node_a += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connections
node_a += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
