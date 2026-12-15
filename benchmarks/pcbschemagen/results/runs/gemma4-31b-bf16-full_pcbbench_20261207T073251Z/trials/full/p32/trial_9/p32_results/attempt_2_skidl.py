from skidl import *

# Define Nets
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

# DAC: MCP4921
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC (tie to GND for immediate update)
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
dac_raw_out = Net("DAC_RAW_OUT")
u1[8] += dac_raw_out # Vout

# Op-Amp Buffer: OPA328
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd        # V+
u2[2] += gnd        # V-
u2[3] += dac_raw_out # +IN
buf_out = Net("BUF_OUT")
u2[4] += buf_out     # -IN (Unity gain feedback)
u2[1] += buf_out     # OUT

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

# RC Output Filter
r_filt = R_0805(value="100")
c_filt = C_0805(value="1uF")

buf_out += r_filt[1]
r_filt[2] += vout
vout += c_filt[1]
c_filt[2] += gnd

ERC()
