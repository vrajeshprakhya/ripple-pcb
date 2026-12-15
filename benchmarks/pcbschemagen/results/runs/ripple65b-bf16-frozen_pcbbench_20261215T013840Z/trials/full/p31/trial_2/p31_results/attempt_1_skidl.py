from skidl import *

# External nets
ain  = Net("AIN")
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
cs   = Net("CS")
miso = Net("MISO")

# Internal filtered analog input node
ainp = Net("AINP")

# --- ADC ---
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd    # DVDD
u1[2] += sclk   # SCLK
u1[3] += miso   # SDO / MISO
u1[4] += cs     # CS (active low)
u1[5] += gnd    # AINM -> GND (single-ended)
u1[6] += ainp   # AINP
u1[7] += vdd    # AVDD
u1[8] += gnd    # GND

# --- Passive templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- RC antialiasing filter ---
r_filter = R_0805(value="1k")
c_filter = C_0805(value="1uF")

ain       += r_filter[1]
r_filter[2] += ainp
c_filter[1] += ainp
c_filter[2] += gnd

# --- Supply decoupling (100nF per supply pin) ---
c_dvdd = C_0805(value="100nF")
c_avdd = C_0805(value="100nF")

c_dvdd[1] += vdd
c_dvdd[2] += gnd

c_avdd[1] += vdd
c_avdd[2] += gnd

# --- SPI CS pull-up (10k to VDD when idle) ---
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
