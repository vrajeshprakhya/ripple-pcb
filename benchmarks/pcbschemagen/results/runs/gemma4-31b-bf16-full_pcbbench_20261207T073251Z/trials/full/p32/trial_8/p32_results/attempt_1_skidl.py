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
u_dac[2] += cs         # CS
u_dac[3] += sclk       # SCK
u_dac[4] += mosi       # SDI
u_dac[5] += gnd        # LDAC (immediate update)
u_dac[6] += vref       # Vref

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Decoupling for DAC
c_dac_dec = C_0805(value="100nF")
vdd += c_dac_dec[1]
gnd += c_dac_dec[2]

# RC Filter between DAC and Buffer
# DAC Vout -> R1 -> Buffer +IN; C1 from Buffer +IN to GND
dac_out_net = Net("DAC_OUT_RAW")
u_dac[8] += dac_out_net

r_filt = R_0805(value="1k")
dac_out_net += r_filt[1]

filt_net = Net("FILT_NET")
r_filt[2] += filt_net

c_filt = C_0805(value="1uF")
filt_net += c_filt[1]
gnd += c_filt[2]

# OPA328 Connections (Voltage Follower)
u_buf[5] += vdd        # V+
u_buf[2] += gnd        # V-
u_buf[3] += filt_net   # +IN (from RC filter)
u_buf[4] += u_buf[1]   # -IN connected to OUT for unity gain
u_buf[1] += vout       # OUT

# Decoupling for Buffer
c_buf_dec = C_0805(value="100nF")
vdd += c_buf_dec[1]
gnd += c_buf_dec[2]

ERC()
