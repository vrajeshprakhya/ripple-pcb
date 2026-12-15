from skidl import *

# Define nets
vdd      = Net("VDD")
gnd      = Net("GND")
temp_raw = Net("TEMP_RAW")
temp_adc = Net("TEMP_ADC")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1    = R_0805(value="10k")    # pull-up resistor
r_ntc = R_0805(value="10k")    # NTC thermistor (simulated as fixed resistor)
r2    = R_0805(value="100k")   # series filter resistor
c1    = C_0805(value="100nF")  # filter capacitor

# Connections
vdd      += r1[1]
r1[2]    += temp_raw
r_ntc[1] += temp_raw
r_ntc[2] += gnd

temp_raw += r2[1]
r2[2]    += temp_adc
c1[1]    += temp_adc
c1[2]    += gnd

ERC()
