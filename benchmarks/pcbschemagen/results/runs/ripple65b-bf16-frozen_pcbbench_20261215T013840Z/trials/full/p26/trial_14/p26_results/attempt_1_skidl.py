from skidl import *

# Define nets
vdd     = Net("VDD")
gnd     = Net("GND")
temp_adc = Net("TEMP_ADC")
sense   = Net("SENSE")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1    = R_0805(value="10k")   # Pull-up resistor
r_ntc = R_0805(value="10k")   # NTC thermistor (represented by R)
r3    = R_0805(value="1k")    # Series resistor for RC filter
c1    = C_0805(value="100nF") # Filter capacitor

# Pull-up voltage divider: VDD -> R1 -> SENSE, NTC from SENSE to GND
vdd += r1[1]
r1[2] += sense
r_ntc[1] += sense
r_ntc[2] += gnd

# RC filter: SENSE -> R3 -> TEMP_ADC, C1 from TEMP_ADC to GND
sense += r3[1]
r3[2] += temp_adc
c1[1] += temp_adc
c1[2] += gnd

ERC()
