from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
vref = Net("VREF")
vout = Net("VOUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCP4921 DAC
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC (immediate update)
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
u1_out = Net("DAC_OUT")
u1[8] += u1_out     # Vout

# OPA328 Buffer
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[2] += gnd        # V-
u2[5] += vdd        # V+
u2[1] += vout       # OUT -> VOUT
u2[4] += vout       # -IN (Unity gain feedback)
u2_in = Net("BUF_IN")
u2[3] += u2_in      # +IN

# RC Filter between DAC and Buffer
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")

u1_out += r_filt[1]
r_filt[2] += u2_in
u2_in += c_filt[1]
c_filt[2] += gnd

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Decoupling Capacitors
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

ERC()
