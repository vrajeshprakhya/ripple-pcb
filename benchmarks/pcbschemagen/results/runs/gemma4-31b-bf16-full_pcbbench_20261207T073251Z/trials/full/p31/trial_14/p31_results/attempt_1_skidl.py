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

# ICs
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_ref = Part("test", "REF3033", footprint="test:REF3033")

# Voltage Reference Connections
u_ref[1] += vdd        # IN
u_ref[2] += vref_out   # OUT
u_ref[3] += gnd        # GND

# ADC Power and Reference
# Using the precision reference output to power the ADC for maximum accuracy
u_adc[1] += vref_out   # DVDD
u_adc[7] += vref_out   # AVDD
u_adc[8] += gnd         # GND

# ADC SPI Interface
u_adc[2] += sclk       # SCLK
u_adc[3] += miso       # SDO (MISO)
u_adc[4] += cs         # CS

# ADC Analog Input
# Single-ended configuration: AINM to GND
u_adc[5] += gnd        # AINM

# RC Anti-aliasing Filter: AIN -> R1 -> (C1 || AINP)
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")

ain += r_filt[1]
r_filt[2] += u_adc[6]  # AINP
u_adc[6] += c_filt[1]
c_filt[2] += gnd

# Decoupling Capacitors
c_dec_adc = C_0805(value="100nF")
c_dec_adc[1] += vref_out
c_dec_adc[2] += gnd

c_dec_ref = C_0805(value="100nF")
c_dec_ref[1] += vdd
c_dec_ref[2] += gnd

# SPI Chip Select Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
