from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# ICs
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328", footprint="test:OPA328")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r_cs     = R_0805(value="10k")
r_filter = R_0805(value="1k")

# Capacitors
c_filter = C_0805(value="100nF")
c_dec1   = C_0805(value="100nF")
c_dec2   = C_0805(value="100nF")

# MCP4921 connections
u1[1] += vdd          # Vdd
u1[2] += cs           # CS
u1[3] += sclk         # SCK
u1[4] += mosi         # SDI
u1[5] += gnd          # LDAC tied to GND for immediate update
u1[6] += vref         # Vref
u1[7] += gnd          # Vss
u1[8] += r_filter[1]  # DAC output to RC filter

# RC filter
r_filter[2] += u2[3]  # to op amp +IN
c_filter[1] += u2[3]
c_filter[2] += gnd

# OPA328 buffer (voltage follower)
u2[1] += vout         # OUT
u2[2] += gnd          # V-
u2[3] += r_filter[2]  # +IN (already connected)
u2[4] += vout         # -IN (feedback)
u2[5] += vdd          # V+

# CS pull-up
r_cs[1] += vdd
r_cs[2] += cs

# Decoupling capacitors
c_dec1[1] += vdd
c_dec1[2] += gnd
c_dec2[1] += vdd
c_dec2[2] += gnd

ERC()
