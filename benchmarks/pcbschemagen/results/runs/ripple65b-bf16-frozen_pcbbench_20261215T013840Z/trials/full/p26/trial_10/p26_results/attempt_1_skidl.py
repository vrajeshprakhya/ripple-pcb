from skidl import *

# Nets
vdd       = Net("VDD")
gnd       = Net("GND")
temp_div  = Net("TEMP_DIV")   # divider tap before RC filter
temp_adc  = Net("TEMP_ADC")   # filtered ADC input (output)

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Divider: VDD -> R1 -> TEMP_DIV -> NTC -> GND
r1    = R_0805(value="10k")   # pull-up resistor
r_ntc = R_0805(value="10k")   # NTC thermistor (nominal 10k @ 25 degC)

vdd      += r1[1]
r1[2]    += temp_div
temp_div += r_ntc[1]
r_ntc[2] += gnd

# RC low-pass filter: TEMP_DIV -> R2 -> TEMP_ADC, C1 to GND
r2 = R_0805(value="1k")       # series isolation resistor
c1 = C_0805(value="100nF")    # filter capacitor

temp_div += r2[1]
r2[2]    += temp_adc
c1[1]    += temp_adc
c1[2]    += gnd

ERC()
