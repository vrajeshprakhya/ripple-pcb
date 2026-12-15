from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
temp_adc = Net("TEMP_ADC")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1 = R_0805(value="10k")   # Pull-up resistor
ntc = R_0805(value="10k")  # NTC thermistor (nominal 10k at 25°C)
r3 = R_0805(value="1k")    # Series resistor for RC filter
c1 = C_0805(value="100nF") # Filter capacitor

# Connections
vdd += r1[1]
r1[2] += ntc[1]
ntc[2] += gnd
r1[2] += r3[1]  # Divider node to series resistor
r3[2] += temp_adc
c1[1] += temp_adc
c1[2] += gnd

ERC()
