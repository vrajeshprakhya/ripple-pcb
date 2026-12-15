from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")
vref = Net("VREF")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Voltage Reference
u_ref = Part("test", "REF3033", footprint="test:REF3033")
u_ref[1] += vdd
u_ref[2] += vref
u_ref[3] += gnd

# Decoupling for REF3033 Supply (Fixes Critical Error)
c_ref_in = C_0805(value="100nF")
c_ref_in[1] += vdd
c_ref_in[2] += gnd

# Reference output stability capacitor
c_ref_out = C_0805(value="1uF")
c_ref_out[1] += vref
c_ref_out[2] += gnd

# ADC
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc[1] += vref    # DVDD
u_adc[2] += sclk    # SCLK
u_adc[3] += miso    # SDO
u_adc[4] += cs      # CS
u_adc[5] += gnd     # AINM (Single ended)
u_adc[6] += Net("AIN_FILTERED") # AINP
u_adc[7] += vref    # AVDD
u_adc[8] += gnd     # GND

# ADC Decoupling (100nF for each supply pin)
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += u_adc[1]
c_dvdd[2] += gnd

c_avdd = C_0805(value="100nF")
c_avdd[1] += u_adc[7]
c_avdd[2] += gnd

# RC Antialiasing Filter
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")
ain += r_filt[1]
r_filt[2] += u_adc[6]
u_adc[6] += c_filt[1]
c_filt[2] += gnd

# SPI Chip Select Pull-up
r_cs_pu = R_0805(value="10k")
vdd += r_cs_pu[1]
r_cs_pu[2] += cs

ERC()
