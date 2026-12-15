from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
div_net = Net("DIV_NET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
# Pull-up resistor for the NTC divider
r_pull = R_0805(value="10k")

# NTC Thermistor (represented as a resistor for the schematic)
r_ntc = R_0805(value="10k_NTC")

# RC Filter components
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

# Connections
# Voltage Divider: VDD -> R_pull -> DIV_NET -> R_ntc -> GND
vdd += r_pull[1]
r_pull[2] += div_net
div_net += r_ntc[1]
r_ntc[2] += gnd

# RC Filter: DIV_NET -> R_filter -> TEMP_ADC -> C_filter -> GND
div_net += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
