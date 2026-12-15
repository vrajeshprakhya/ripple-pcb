from skidl import *

# ---- Nets ----
ain   = Net("AIN")
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
cs    = Net("CS")
miso  = Net("MISO")

# ---- ADC ----
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd      # DVDD
u1[2] += sclk     # SCLK
u1[3] += miso     # SDO / MISO
u1[4] += cs       # CS (active low)
u1[5] += gnd      # AINM (single-ended)
u1[6] += Net("AINP_FILT")  # AINP (driven through RC filter)
u1[7] += vdd      # AVDD
u1[8] += gnd      # GND

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- RC antialiasing filter ----
r_f = R_0805(value="1k")
c_f = C_0805(value="100nF")

ain += r_f[1]
r_f[2] += u1[6]
c_f[1] += u1[6]
c_f[2] += gnd

# ---- Supply decoupling (100nF each) ----
c_dvdd = C_0805(value="100nF")
c_avdd = C_0805(value="100nF")

c_dvdd[1] += vdd
c_dvdd[2] += gnd

c_avdd[1] += vdd
c_avdd[2] += gnd

# ---- CS pull-up (10k) ----
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
