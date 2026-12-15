from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
div_node = Net("DIV_NODE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
r_pull = R_0805(value="10k")
r_ntc = R_0805(value="10k")  # Representing the NTC Thermistor
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")

# Voltage Divider Connection
vdd += r_pull[1]
r_pull[2] += div_node
div_node += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connection
div_node += r_filt[1]
r_filt[2] += temp_adc
temp_adc += c_filt[1]
c_filt[2] += gnd

ERC()
