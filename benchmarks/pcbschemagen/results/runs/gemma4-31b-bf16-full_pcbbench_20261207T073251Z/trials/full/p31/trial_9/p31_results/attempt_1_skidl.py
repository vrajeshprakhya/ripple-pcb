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
c_ref = C_0805(value="1uF")
c_ref[1] += vref_out
c_ref[2] += gnd

# ADC
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc[1] += vdd          # DVDD
u_adc[7] += vref_out     # AVDD (Reference)
u_adc[8] += gnd          # GND
u_adc[2] += sclk         # SCLK
u_adc[3] += miso         # SDO
u_adc[4] += cs           # CS
u_adc[5] += gnd          # AINM (Single ended)
u_adc[6] += Net("AIN_FILTERED") # AINP

# ADC Decoupling (100nF for each supply pin)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vref_out
c_dec2[2] += gnd

# Antialiasing Filter (AIN -> R -> C -> GND)
r_filt = R_0805(value="1k")
c_filt = C_0805(value="10nF")
ain += r_filt[1]
r_filt[2] += Net("AIN_FILTERED")
Net("AIN_FILTERED") += c_filt[1]
c_filt[2] += gnd

# SPI Chip Select Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
