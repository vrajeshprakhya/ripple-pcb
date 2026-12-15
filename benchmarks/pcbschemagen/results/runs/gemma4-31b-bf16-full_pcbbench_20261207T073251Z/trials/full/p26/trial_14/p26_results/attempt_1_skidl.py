from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
divider_node = Net("DIVIDER_NODE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
# Pull-up resistor for the NTC divider
r_pullup = R_0805(value="10k")
# The NTC Thermistor (modeled as a resistor)
r_ntc = R_0805(value="10k")
# RC Filter Resistor
r_filter = R_0805(value="1k")
# RC Filter Capacitor
c_filter = C_0805(value="100nF")

# Connections
# Voltage Divider: VDD -> R_pullup -> Divider Node -> R_ntc -> GND
vdd += r_pullup[1]
r_pullup[2] += divider_node
divider_node += r_ntc[1]
r_ntc[2] += gnd

# RC Filter: Divider Node -> R_filter -> TEMP_ADC -> C_filter -> GND
divider_node += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
