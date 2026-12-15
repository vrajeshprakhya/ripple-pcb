from skidl import *

# ============================================================
# Nets (signals and power rails)
# ============================================================
vdd     = Net("VDD")        # 3.3V supply
gnd     = Net("GND")        # Ground
rtdin_p = Net("RTDIN+")     # RTD input positive
rtdin_n = Net("RTDIN-")     # RTD input negative
sclk    = Net("SCLK")       # SPI clock input
mosi    = Net("MOSI")       # SPI data input
cs      = Net("CS")         # SPI chip select (active low)
miso    = Net("MISO")       # SPI data output

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MAX31865 - RTD-to-digital converter
# ============================================================
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# --- Power supply (3.3V) ---
u1[19] += vdd      # DVDD (digital supply)
u1[20] += vdd      # VDD  (analog supply)

# --- Ground pins ---
u1[10] += gnd      # GND1 (analog)
u1[15] += gnd      # DGND (digital)
u1[16] += gnd      # GND2 (analog)
u1[21] += gnd      # GND3 (analog)

# --- SPI interface ---
u1[11] += mosi     # SDI (MOSI)
u1[12] += sclk     # SCLK
u1[13] += cs       # CS (active low)
u1[14] += miso     # SDO (MISO)

# --- RTD connections (4-wire) ---
u1[7]  += rtdin_p  # RTDIN+
u1[8]  += rtdin_n  # RTDIN-
u1[5]  += rtdin_p  # FORCE+  (excitation +)
u1[9]  += rtdin_n  # FORCE-  (excitation -)

# --- Reference inputs ---
u1[3]  += gnd      # REFIN- to ground

# --- Unused pins marked NC ---
u1[1]  += NC       # BIAS
u1[4]  += NC       # ISENSOR
u1[6]  += NC       # FORCE2
u1[17] += NC       # NC
u1[18] += NC       # DRDY

# ============================================================
# Reference resistor (430 ohm, PT100 0degC reference)
# ============================================================
r_ref = R_0805(value="430")
r_ref[1] += u1[2]      # REFIN+
r_ref[2] += gnd        # to ground

# ============================================================
# Decoupling capacitors (100nF) - one per supply pin
# ============================================================
c_vdd = C_0805(value="100nF")
c_vdd[1] += u1[20]     # analog VDD
c_vdd[2] += gnd

c_dvdd = C_0805(value="100nF")
c_dvdd[1] += u1[19]    # digital DVDD
c_dvdd[2] += gnd

# ============================================================
# CS pull-up resistor (10k) - idle high
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# ============================================================
# MISO output RC low-pass filter
# ============================================================
r_filt = R_0805(value="100")
r_filt[1] += u1[14]    # series resistor from SDO
r_filt[2] += miso      # to MISO output net

c_filt = C_0805(value="100nF")
c_filt[1] += miso      # shunt to ground
c_filt[2] += gnd

ERC()
