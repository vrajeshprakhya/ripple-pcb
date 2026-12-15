from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
v_div = Net("V_DIV")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# Pull-up resistor for the NTC divider
r_pull = R_0805(value="10k")
# NTC Thermistor (represented as a resistor)
r_ntc = R_0805(value="10k") 
# RC Filter series resistor
r_filter = R_0805(value="1k")
# RC Filter capacitor
c_filter = C_0805(value="100nF")

# Voltage Divider Connections
vdd += r_pull[1]
r_pull[2] += v_div
v_div += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connections
v_div += r_filter[1]
r_filter[2] += temp_adc
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
