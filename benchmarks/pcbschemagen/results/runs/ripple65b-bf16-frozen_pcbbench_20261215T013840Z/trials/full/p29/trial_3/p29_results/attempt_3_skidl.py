from skidl import *

# ============================================================
# Nets
# ============================================================
rtdin_p = Net("RTDIN+")     # External RTD input positive
rtdin_n = Net("RTDIN-")     # External RTD input negative
vdd     = Net("VDD")        # 3.3V supply
gnd     = Net("GND")        # Ground
sclk    = Net("SCLK")       # SPI clock from host
mosi    = Net("MOSI")       # SPI data from host
cs      = Net("CS")         # SPI chip select (active low)
miso    = Net("MISO")       # SPI data to host

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MAX31865 - RTD-to-digital converter
# ============================================================
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# --- Power (3.3V) ---
u1[19] += vdd      # DVDD - digital supply
u1[20] += vdd      # VDD  - analog supply

# --- Grounds ---
u1[10] += gnd      # GND1 - analog ground
u1[15] += gnd      # DGND - digital ground
u1[16] += gnd      # GND2 - analog ground
u1[21] += gnd      # GND3 - analog ground

# --- SPI interface ---
u1[11] += mosi     # SDI  - SPI data input (MOSI)
u1[12] += sclk     # SCLK - SPI clock
u1[13] += cs       # CS   - chip select (active low)
u1[14] += miso     # SDO  - SPI data output (MISO)

# --- 4-wire RTD connections ---
u1[7]  += rtdin_p  # RTDIN+ - RTD sense positive
u1[8]  += rtdin_n  # RTDIN- - RTD sense negative
u1[5]  += rtdin_p  # FORCE+ - RTD excitation drive +
u1[9]  += rtdin_n  # FORCE- - RTD excitation drive -
u1[6]  += rtdin_n  # FORCE2 - RTD drive return (4-wire)

# --- Unused pins ---
u1[1]  += NC       # BIAS
u1[4]  += NC       # ISENSOR
u1[17] += NC       # NC
u1[18] += NC       # DRDY (not used)

# ============================================================
# Precision reference resistor (REFIN+ to REFIN-)
# ============================================================
r_ref = R_0805(value="10k")
u1[2] += r_ref[1]  # REFIN+
r_ref[2] += u1[3]  # REFIN-

# ============================================================
# Decoupling capacitors
# ============================================================
# Analog supply decoupling (VDD to GND1)
c_vdda = C_0805(value="100nF")
c_vdda[1] += u1[20]
c_vdda[2] += u1[10]

# Digital supply decoupling (DVDD to DGND)
c_vddd = C_0805(value="100nF")
c_vddd[1] += u1[19]
c_vddd[2] += u1[15]

# Bulk decoupling
c_bulk = C_0805(value="1uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# ============================================================
# MISO output filter (RC low-pass)
# ============================================================
r_miso = R_0805(value="100")
r_miso[1] += u1[14]
r_miso[2] += miso

c_miso = C_0805(value="100nF")
c_miso[1] += miso
c_miso[2] += gnd

# ============================================================
# SPI CS pull-up (10k)
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
