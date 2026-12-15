from skidl import *

# Nets
vdd     = Net("VDD")
gnd     = Net("GND")
temp_adc = Net("TEMP_ADC")
div_node = Net("DIV_NODE")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Pull-up resistor (top of divider)
r1 = R_0805(value="10k")

# NTC thermistor (modeled as a 10k resistor at 25 degC), bottom of divider
r_ntc = R_0805(value="10k")

# Series resistor for the RC low-pass filter
r2 = R_0805(value="10k")

# Filter capacitor
c1 = C_0805(value="100nF")

# Voltage divider: VDD -> r1 -> div_node -> r_ntc -> GND
vdd     += r1[1]
r1[2]   += div_node
r_ntc[1] += div_node
r_ntc[2] += gnd

# RC low-pass filter: div_node -> r2 -> temp_adc, with c1 to GND
r2[1]   += div_node
r2[2]   += temp_adc
c1[1]   += temp_adc
c1[2]   += gnd

ERC()
