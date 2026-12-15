from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_ref = Part("test", "REF3033", footprint="test:REF3033")

# Power and Reference
# REF3033 provides the precision 3.3V
u_ref[1] += vdd
u_ref[3] += gnd
vref_out = Net("VREF_OUT")
u_ref[2] += vref_out

# Decoupling for Reference
cref = C_0805(value="1uF")
cref[1] += vref_out
cref[2] += gnd

# ADC Power Connections
# AVDD and DVDD connected to the precision reference output
u_adc[7] += vref_out  # AVDD
u_adc[1] += vref_out  # DVDD
u_adc[8] += gnd       # GND

# Decoupling for ADC (100nF per supply pin as required)
cadvd = C_0805(value="100nF")
cadvd[1] += vref_out
cadvd[2] += gnd

cdvd = C_0805(value="100nF")
cdvd[1] += vref_out
cdvd[2] += gnd

# Analog Input Path (RC Antialiasing Filter)
r_filt = R_0805(value="1k")
c_filt = C_0805(value="1nF")
ain_filtered = Net("AIN_FILTERED")

ain += r_filt[1]
r_filt[2] += ain_filtered
ain_filtered += c_filt[1]
c_filt[2] += gnd

u_adc[6] += ain_filtered # AINP
u_adc[5] += gnd           # AINM (Single-ended)

# SPI Interface
u_adc[2] += sclk          # SCLK
u_adc[4] += cs            # CS
u_adc[3] += miso          # SDO (MISO)

# CS Pull-up Resistor
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
