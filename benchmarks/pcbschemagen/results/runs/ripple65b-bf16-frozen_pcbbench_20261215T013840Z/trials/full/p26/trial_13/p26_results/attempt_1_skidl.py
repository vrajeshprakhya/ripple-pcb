from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Resistor template (R_0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")        # Pull-up resistor
r2 = R_0805(value="10k")        # Series resistor for RC filter
r_ntc = R_0805(value="10k")     # NTC thermistor (modeled as 10k at 25°C)

# Capacitor template (C_0805 footprint)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")      # Filter capacitor

# Internal node for voltage divider junction
node_a = Net("NODE_A")

# Voltage divider: VDD -> r1 -> node_a -> r_ntc -> GND
vdd += r1[1]
r1[2] += node_a
node_a += r_ntc[1]
r_ntc[2] += gnd

# RC filter: node_a -> r2 -> temp_adc -> c1 -> GND
node_a += r2[1]
r2[2] += temp_adc
c1[1] += temp_adc
c1[2] += gnd

ERC()
