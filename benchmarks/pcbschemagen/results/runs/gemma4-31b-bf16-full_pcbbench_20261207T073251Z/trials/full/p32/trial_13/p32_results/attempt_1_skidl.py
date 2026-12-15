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

# ICs
u_dac = Part("test", "MCP4921", footprint="test:MCP4921")
u_buf = Part("test", "OPA328", footprint="test:OPA328")

# MCP4921 Connections
u_dac[1] += vdd      # Vdd
u_dac[7] += gnd      # Vss
u_dac[2] += cs       # CS
u_dac[3] += sclk     # SCK
u_dac[4] += mosi     # SDI
u_dac[5] += gnd      # LDAC (immediate update)
u_dac[6] += vref     # Vref

# SPI CS Pull-up Rule
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Decoupling for DAC
c_dec_dac = C_0805(value="100nF")
c_dec_dac[1] += vdd
c_dec_dac[2] += gnd

# RC Filter between DAC and Buffer
# DAC Vout -> R_filt -> Buffer +IN
#              |
#            C_filt
#              |
#             GND
dac_out_net = Net("DAC_OUT_RAW")
u_dac[8] += dac_out_net

r_filt = R_0805(value="1k")
dac_out_net += r_filt[1]

filt_net = Net("FILT_NET")
r_filt[2] += filt_net

c_filt = C_0805(value="100nF")
filt_net += c_filt[1]
c_filt[2] += gnd

# OPA328 Buffer Connections
u_buf[5] += vdd      # V+
u_buf[2] += gnd      # V-
u_buf[3] += filt_net # +IN (Non-inverting input)
u_buf[1] += vout     # OUT
u_buf[4] += vout     # -IN (Unity gain feedback)

# Decoupling for Buffer
c_dec_buf = C_0805(value="100nF")
c_dec_buf[1] += vdd
c_dec_buf[2] += gnd

ERC()
