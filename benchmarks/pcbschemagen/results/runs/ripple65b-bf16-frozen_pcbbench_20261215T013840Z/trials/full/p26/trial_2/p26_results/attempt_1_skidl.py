from skidl import *

# Define nets
vdd      = Net("VDD")
gnd      = Net("GND")
temp_adc = Net("TEMP_ADC")
temp_raw = Net("TEMP_RAW")   # internal divider node

# Passive component templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r_pullup = R_0805(value="10k")   # pull-up resistor
r_ntc    = R_0805(value="10k")   # NTC thermistor (10k at 25°C)
r_series = R_0805(value="1k")    # series resistor for RC filter
c_filter = C_0805(value="100nF") # filter capacitor

# Connect pull-up resistor: VDD -> r_pullup -> TEMP_RAW
vdd      += r_pullup[1]
r_pullup[2] += temp_raw

# Connect NTC thermistor: TEMP_RAW -> r_ntc -> GND
temp_raw += r_ntc[1]
r_ntc[2]  += gnd

# Connect series resistor: TEMP_RAW -> r_series -> TEMP_ADC
temp_raw += r_series[1]
r_series[2] += temp_adc

# Connect filter capacitor: TEMP_ADC -> c_filter -> GND
temp_adc += c_filter[1]
c_filter[2] += gnd

ERC()
