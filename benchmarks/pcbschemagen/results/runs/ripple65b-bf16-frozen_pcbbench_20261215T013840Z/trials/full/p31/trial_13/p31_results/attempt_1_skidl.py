from skidl import *

# ---------- Nets ----------
ain     = Net("AIN")
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
cs      = Net("CS")
miso    = Net("MISO")
filt    = Net("FILTERED")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- ADS7042 ADC ----------
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd     # DVDD
u1[2] += sclk    # SCLK
u1[3] += miso    # SDO (MISO output)
u1[4] += cs      # CS (active low)
u1[5] += gnd     # AINM (single-ended: to GND)
u1[6] += filt    # AINP (through RC filter)
u1[7] += vdd     # AVDD
u1[8] += gnd     # GND

# ---------- RC antialiasing filter ----------
r1 = R_0805(value="10k")
c1 = C_0805(value="100nF")
ain  += r1[1]
r1[2] += filt
filt += c1[1]
c1[2] += gnd

# ---------- Decoupling capacitors (100nF per supply pin) ----------
c2 = C_0805(value="100nF")   # DVDD decoupling
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")   # AVDD decoupling
c3[1] += vdd
c3[2] += gnd

# ---------- SPI chip-select pull-up ----------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
