from skidl import *

# ---- Nets ----
ain  = Net("AIN")
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
cs   = Net("CS")
miso = Net("MISO")

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Instantiate passives BEFORE use ----
# RC antialiasing filter
r_filter = R_0805(value="10k")
c_filter = C_0805(value="100nF")

# Decoupling capacitors (100nF each)
c_dvdd = C_0805(value="100nF")
c_avdd = C_0805(value="100nF")

# CS pull-up
r_cs = R_0805(value="10k")

# ---- ADC ----
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd   # DVDD
u1[2] += sclk  # SCLK
u1[3] += miso  # SDO -> MISO
u1[4] += cs    # CS (active low)
u1[5] += gnd   # AINM -> GND (single-ended)
u1[6] += r_filter[2]  # AINP <- RC filter output
u1[7] += vdd   # AVDD
u1[8] += gnd   # GND

# ---- RC antialiasing filter connections ----
ain += r_filter[1]
r_filter[2] += u1[6]
c_filter[1] += u1[6]
c_filter[2] += gnd

# ---- Decoupling capacitor connections ----
c_dvdd[1] += u1[1]  # DVDD
c_dvdd[2] += gnd

c_avdd[1] += u1[7]  # AVDD
c_avdd[2] += gnd

# ---- CS pull-up connections ----
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
