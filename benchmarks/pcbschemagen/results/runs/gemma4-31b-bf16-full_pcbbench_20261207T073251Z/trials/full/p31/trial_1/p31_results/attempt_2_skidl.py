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
u_ref[1] += vdd        # IN
u_ref[2] += vref_out   # OUT
u_ref[3] += gnd         # GND

# Decoupling for REF3033 supply (Fixes Topology Verification Error)
c_ref_in_dec = C_0805(value="100nF")
c_ref_in_dec[1] += vdd
c_ref_in_dec[2] += gnd

# Reference Output Stability
c_ref_out_dec = C_0805(value="1uF")
c_ref_out_dec[1] += vref_out
c_ref_out_dec[2] += gnd

# ADC
u_adc = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc[1] += vref_out    # DVDD
u_adc[7] += vref_out    # AVDD
u_adc[8] += gnd         # GND
u_adc[2] += sclk        # SCLK
u_adc[3] += miso        # SDO
u_adc[4] += cs          # CS
u_adc[5] += gnd         # AINM (Single-ended)

# ADC Decoupling (100nF for each supply pin)
c_adc_dec1 = C_0805(value="100nF")
c_adc_dec1[1] += vref_out
c_adc_dec1[2] += gnd

c_adc_dec2 = C_0805(value="100nF")
c_adc_dec2[1] += vref_out
c_adc_dec2[2] += gnd

# Anti-aliasing Filter (RC)
r_filter = R_0805(value="1k")
c_filter = C_0805(value="10nF")
ain += r_filter[1]
r_filter[2] += u_adc[6] # AINP
u_adc[6] += c_filter[1]
c_filter[2] += gnd

# SPI Chip Select Pull-up
r_cs_pull = R_0805(value="10k")
vdd += r_cs_pull[1]
cs += r_cs_pull[2]

ERC()
