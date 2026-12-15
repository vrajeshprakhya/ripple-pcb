from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")
vref = Net("VREF")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_ref = Part("test", "REF3033", footprint="test:REF3033")

# Power and Reference
u_ref[1] += vdd    # IN
u_ref[3] += gnd    # GND
u_ref[2] += vref   # OUT

# ADC Power and Reference
u_adc[1] += vdd    # DVDD
u_adc[7] += vref   # AVDD (Reference)
u_adc[8] += gnd    # GND

# Decoupling Capacitors
c_dec_adc = C_0805(value="100nF")
c_dec_adc[1] += vdd
c_dec_adc[2] += gnd

c_dec_ref = C_0805(value="100nF")
c_dec_ref[1] += vref
c_dec_ref[2] += gnd

# Analog Input with RC Antialiasing Filter
r_filter = R_0805(value="1k")
c_filter = C_0805(value="1uF")

ain += r_filter[1]
r_filter[2] += u_adc[6] # AINP
u_adc[6] += c_filter[1]
c_filter[2] += gnd

# Single-ended config
u_adc[5] += gnd    # AINM

# SPI Interface
u_adc[2] += sclk   # SCLK
u_adc[4] += cs     # CS
u_adc[3] += miso   # SDO

# CS Pull-up Resistor
r_cs_pullup = R_0805(value="10k")
vdd += r_cs_pullup[1]
r_cs_pullup[2] += cs

ERC()
