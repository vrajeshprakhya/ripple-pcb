from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")
avdd = Net("AVDD")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_ref = Part("test", "REF3033", footprint="test:REF3033")

# Power Connections
u_adc[1] += vdd   # DVDD
u_adc[8] += gnd   # GND

u_ref[1] += vdd   # IN
u_ref[3] += gnd   # GND
u_ref[2] += avdd  # OUT -> AVDD

u_adc[7] += avdd  # AVDD

# Decoupling
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

c_avdd = C_0805(value="100nF")
c_avdd[1] += avdd
c_avdd[2] += gnd

# Reference stability capacitor
c_ref = C_0805(value="1uF")
c_ref[1] += avdd
c_ref[2] += gnd

# Analog Input with RC Antialiasing Filter
r_filter = R_0805(value="1k")
c_filter = C_0805(value="1uF")

ain += r_filter[1]
r_filter[2] += u_adc[6] # AINP
u_adc[6] += c_filter[1]
c_filter[2] += gnd

# Single-ended configuration
u_adc[5] += gnd # AINM

# SPI Interface
u_adc[2] += sclk # SCLK
u_adc[4] += cs   # CS
u_adc[3] += miso # SDO (MISO)

# CS Pull-up resistor
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
