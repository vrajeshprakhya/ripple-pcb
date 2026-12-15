from skidl import *

# Define nets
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

# DAC: MCP4921
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC (immediate update)
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
# u1[8] is Vout

# DAC Decoupling
c_dac_dec = C_0805(value="100nF")
c_dac_dec[1] += vdd
c_dac_dec[2] += gnd

# SPI CS Pull-up
r_cs_pull = R_0805(value="10k")
r_cs_pull[1] += vdd
r_cs_pull[2] += cs

# RC Filter between DAC and Buffer
# Cutoff approx 159Hz: R=1k, C=1uF
dac_filtered = Net("DAC_FILTERED")
r_filt = R_0805(value="1k")
c_filt = C_0805(value="1uF")

u1[8] += r_filt[1]
r_filt[2] += dac_filtered
dac_filtered += c_filt[1]
c_filt[2] += gnd

# Buffer: OPA328
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd        # V+
u2[2] += gnd        # V-
u2[3] += dac_filtered # +IN
u2[4] += u2[1]      # -IN connected to OUT (Unity Gain)
u2[1] += vout       # OUT

# Op-Amp Decoupling
c_opamp_dec = C_0805(value="100nF")
c_opamp_dec[1] += vdd
c_opamp_dec[2] += gnd

ERC()
