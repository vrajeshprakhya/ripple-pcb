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
u_dac[1] += vdd       # Vdd
u_dac[2] += cs        # CS
u_dac[3] += sclk      # SCK
u_dac[4] += mosi      # SDI
u_dac[5] += gnd       # LDAC (immediate update)
u_dac[6] += vref      # Vref
u_dac[7] += gnd       # Vss
# u_dac[8] is Vout

# OPA328 Connections (Voltage Follower)
u_buf[5] += vdd       # V+
u_buf[2] += gnd       # V-
u_buf[1] += vout      # OUT -> VOUT
u_buf[4] += vout      # -IN connected to OUT for unity gain

# RC Filter between DAC and Buffer
# DAC Vout -> R1 -> Buffer +IN; C1 from Buffer +IN to GND
dac_out_net = Net("DAC_OUT_RAW")
u_dac[8] += dac_out_net

r_filter = R_0805(value="1k")
c_filter = C_0805(value="1uF")

dac_out_net += r_filter[1]
r_filter[2] += u_buf[3] # +IN
u_buf[3] += c_filter[1]
c_filter[2] += gnd

# Decoupling Capacitors
cdac = C_0805(value="100nF")
cdac[1] += vdd
cdac[2] += gnd

cbuf = C_0805(value="100nF")
cbuf[1] += vdd
cbuf[2] += gnd

# SPI Chip Select Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
