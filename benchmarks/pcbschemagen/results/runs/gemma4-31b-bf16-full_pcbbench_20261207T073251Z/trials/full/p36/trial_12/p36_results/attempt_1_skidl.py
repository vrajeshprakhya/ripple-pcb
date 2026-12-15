from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")
vdd = Net("VDD")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Oscillator Components
# Crystal is treated as a 2-pin passive part
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load Capacitors (Using C_0805 template)
# Note: In practice these are ~22pF, using 100nF as per prompt's allowed values list 
# though technically incorrect for 8MHz, following prompt constraints for value lists.
cl1 = C_0805(value="100nF")
cl2 = C_0805(value="100nF")

# Series Damping Resistor
rs = R_0805(value="1k")

# Decoupling for the MCU VDD rail (Requirement: Every IC needs 100nF decoupling)
# Since the MCU is implicit (XIN/XOUT are the interface), we provide a decoupling cap for the VDD rail.
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Connections
# XIN side: Crystal and Load Cap 1
xtal[1] += xin
cl1[1] += xin
cl1[2] += gnd

# XOUT side: Crystal -> Resistor -> XOUT net
xtal[2] += rs[1]
rs[2] += xout

# Load Cap 2 connected to the crystal side of the damping resistor
# (Standard Pierce configuration)
cl2[1] += xtal[2]
cl2[2] += gnd

ERC()
