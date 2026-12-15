from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")
vref_out = Net("VREF_OUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Voltage Reference
u_ref = Part("test", "REF3033", footprint="test:REF3033")
u_ref[1] += vdd
u_ref[2] += vref_out
u_ref[3] += gnd

# Reference Decoupling
c_ref_dec = C_0805(value="100nF")
c_ref_dec[1] += vref_out
c_ref_dec[2] += gnd

# ADC
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc[1] += vdd        # DVDD
u_adc[7] += vref_out   # AVDD (using precision reference)
u_adc[8] += gnd        # GND
u_adc[2] += sclk       # SCLK
u_adc[3] += miso       # SDO
u_adc[4] += cs         # CS
u_adc[5] += gnd        # AINM (Single-ended)

# ADC Decoupling
c_adc_dec = C_0805(value="100nF")
c_adc_dec[1] += vdd
c_adc_dec[2] += gnd

# RC Antialiasing Filter
r_filter = R_0805(value="1k")
c_filter = C_0805(value="1uF")
ain += r_filter[1]
r_filter[2] += u_adc[6] # AINP
u_adc[6] += c_filter[1]
c_filter[2] += gnd

# SPI Chip Select Pull-up
r_cs_pullup = R_0805(value="10k")
vdd += r_cs_pullup[1]
cs += r_cs_pullup[2]

ERC()
