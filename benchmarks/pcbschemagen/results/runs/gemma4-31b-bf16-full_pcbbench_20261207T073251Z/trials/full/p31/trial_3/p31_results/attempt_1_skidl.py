from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
sclk = Net("SCLK")
cs = Net("CS")
miso = Net("MISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_ref = Part("test", "REF3033", footprint="test:REF3033")

# Power and Reference Connections
u_ref[1] += vdd      # IN
u_ref[3] += gnd      # GND
vref_out = Net("VREF_OUT")
u_ref[2] += vref_out # OUT

# ADS7042 Power
u_adc[1] += vdd      # DVDD
u_adc[7] += vref_out # AVDD (Reference)
u_adc[8] += gnd      # GND

# Decoupling Capacitors
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vref_out
c_dec2[2] += gnd

# Analog Input Path (RC Anti-aliasing Filter)
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")

ain += r_filt[1]
r_filt[2] += u_adc[6] # AINP
u_adc[6] += c_filt[1]
c_filt[2] += gnd

# Single-ended configuration
u_adc[5] += gnd      # AINM

# SPI Interface
u_adc[2] += sclk     # SCLK
u_adc[4] += cs       # CS
u_adc[3] += miso     # SDO

# SPI Chip Select Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
