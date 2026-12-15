from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")
divider_node = Net("DIVIDER_NODE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
r_pull = R_0805(value="10k")    # Pull-up resistor
r_ntc = R_0805(value="10k")     # NTC Thermistor (modeled as resistor)
r_filt = R_0805(value="1k")     # RC Filter resistor
c_filt = C_0805(value="100nF")  # RC Filter capacitor

# Voltage Divider Connection
vdd += r_pull[1]
r_pull[2] += divider_node
divider_node += r_ntc[1]
r_ntc[2] += gnd

# RC Filter Connection
divider_node += r_filt[1]
r_filt[2] += temp_adc
temp_adc += c_filt[1]
c_filt[2] += gnd

ERC()
