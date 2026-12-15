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

# ICs
u_dac = Part("test", "MCP4921", footprint="test:MCP4921")
u_buf = Part("test", "OPA328", footprint="test:OPA328")

# MCP4921 Connections
u_dac[1] += vdd        # Vdd
u_dac[7] += gnd        # Vss
u_dac[2] += cs        # CS
u_dac[3] += sclk       # SCK
u_dac[4] += mosi       # SDI
u_dac[5] += gnd        # LDAC (Immediate update)
u_dac[6] += vref       # Vref
dac_out_raw = Net("DAC_RAW")
u_dac[8] += dac_out_raw # Vout

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# RC Filter
r_filt = R_0805(value="1k")
c_filt = C_0805(value="1uF")
dac_out_raw += r_filt[1]
filt_out = Net("FILT_OUT")
r_filt[2] += filt_out
filt_out += c_filt[1]
c_filt[2] += gnd

# OPA328 Buffer Connections
u_buf[5] += vdd        # V+
u_buf[2] += gnd        # V-
u_buf[3] += filt_out   # +IN
u_buf[4] += u_buf[1]   # -IN connected to OUT (Unity Gain)
u_buf[1] += vout       # OUT

# Decoupling Capacitors
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

ERC()
