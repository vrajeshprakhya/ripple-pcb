from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
vref = Net("VREF")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCP4921 DAC
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC (Immediate update)
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
dac_out = Net("DAC_OUT")
u1[8] += dac_out     # Vout

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Decoupling for MCP4921
c_dec1 = C_0805(value="100nF")
vdd += c_dec1[1]
gnd += c_dec1[2]

# RC Filter
r_filt = R_0805(value="1k")
c_filt = C_0805(value="1uF")
filt_out = Net("FILT_OUT")

dac_out += r_filt[1]
r_filt[2] += filt_out
filt_out += c_filt[1]
c_filt[2] += gnd

# OPA328 Buffer
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd        # V+
u2[2] += gnd        # V-
u2[3] += filt_out   # +IN
u2[4] += u2[1]      # -IN connected to OUT (Unity Gain)
u2[1] += vout       # OUT

# Decoupling for OPA328
c_dec2 = C_0805(value="100nF")
vdd += c_dec2[1]
gnd += c_dec2[2]

ERC()
