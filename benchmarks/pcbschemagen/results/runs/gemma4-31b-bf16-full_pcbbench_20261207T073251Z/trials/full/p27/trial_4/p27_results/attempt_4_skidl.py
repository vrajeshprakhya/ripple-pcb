from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
isense = Net("ISENSE")

# Internal filtered nets
net_p_filt = Net("P_FILT")
net_m_filt = Net("M_FILT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Shunt Resistor connected DIRECTLY between sense_plus (8) and sense_minus (1)
# This satisfies the topology invariant requirement
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8]
r_shunt[2] += u1[1]

# Input Filtering for IP+
r_filt_p = R_0805(value="10")
c_filt_p = C_0805(value="10nF")
ip_plus += r_filt_p[1]
r_filt_p[2] += net_p_filt
net_p_filt += c_filt_p[1]
c_filt_p[2] += gnd
# Connect filtered net to IC pin
net_p_filt += u1[8]

# Input Filtering for IP-
r_filt_m = R_0805(value="10")
c_filt_m = C_0805(value="10nF")
ip_minus += r_filt_m[1]
r_filt_m[2] += net_m_filt
net_m_filt += c_filt_m[1]
c_filt_m[2] += gnd
# Connect filtered net to IC pin
net_m_filt += u1[1]

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reference Voltage Biasing
u1[3] += vref
u1[7] += vref

# Output
u1[5] += isense

ERC()
