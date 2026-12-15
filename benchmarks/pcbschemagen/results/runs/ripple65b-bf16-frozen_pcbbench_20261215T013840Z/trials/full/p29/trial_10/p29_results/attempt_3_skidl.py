from skidl import *

# ---------- Nets / Power ----------
vdd        = Net("VDD")
gnd        = Net("GND")
rtdin_p    = Net("RTDIN+")
rtdin_n    = Net("RTDIN-")
sclk       = Net("SCLK")
mosi       = Net("MOSI")
cs         = Net("CS")
miso       = Net("MISO")
force_net  = Net("FORCE")
ref_plus   = Net("REFIN+")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- MAX31865 (U1) ----------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power
u1[19] += vdd        # DVDD
u1[20] += vdd        # VDD (analog)
u1[10] += gnd        # GND (analog)
u1[15] += gnd        # DGND
u1[16] += gnd        # GND (analog)
u1[21] += gnd        # GND (analog)

# RTD interface
u1[7]  += rtdin_p    # RTDIN+
u1[8]  += rtdin_n    # RTDIN-
u1[5]  += force_net  # FORCE+
u1[9]  += force_net  # FORCE-  (2-wire: tied together)
force_net += rtdin_n # 2-wire current return to RTDIN-
u1[2]  += ref_plus   # REFIN+
u1[3]  += rtdin_n    # REFIN-  (2-wire: tied to RTDIN-)

# SPI
u1[11] += mosi       # SDI (MOSI)
u1[12] += sclk       # SCLK
u1[13] += cs         # CS (active low)
u1[14] += miso       # SDO (MISO)

# Unused pins -> NC
u1[1]  += NC         # BIAS
u1[4]  += NC         # ISENSOR
u1[6]  += NC         # FORCE2
u1[17] += NC         # NC
u1[18] += NC         # DRDY (unused)

# ---------- Reference resistor (RREF = 430 ohm for PT100) ----------
r_ref = R_0805(value="430")
r_ref[1] += u1[2]    # REFIN+
r_ref[2] += u1[3]    # REFIN-

# ---------- Decoupling capacitors (100nF) ----------
c_vdd = C_0805(value="100nF")
c_vdd[1] += u1[20]   # analog VDD
c_vdd[2] += gnd

c_dvdd = C_0805(value="100nF")
c_dvdd[1] += u1[19]  # digital DVDD
c_dvdd[2] += gnd

# ---------- RTD input filter capacitor ----------
c_filt = C_0805(value="100nF")
c_filt[1] += rtdin_p
c_filt[2] += gnd

# ---------- SPI series termination resistors ----------
r_sclk = R_0805(value="100")
u1[12] += r_sclk[1]
r_sclk[2] += sclk

r_mosi = R_0805(value="100")
u1[11] += r_mosi[1]
r_mosi[2] += mosi

r_miso = R_0805(value="100")
u1[14] += r_miso[1]
r_miso[2] += miso

# ---------- SPI CS pull-up ----------
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
