from skidl import *

# ----------------------------------------------------------------------
# Nets (input/output node names as specified in the task)
# ----------------------------------------------------------------------
RTDIN_p = Net("RTDIN+")
RTDIN_n = Net("RTDIN-")
VDD     = Net("VDD")
GND     = Net("GND")
SCLK    = Net("SCLK")
MOSI    = Net("MOSI")
CS      = Net("CS")
MISO    = Net("MISO")

# ----------------------------------------------------------------------
# Part templates
# ----------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------------------------------------------------
# MAX31865 RTD-to-digital converter
# ----------------------------------------------------------------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# --- Power (3.3 V) -----------------------------------------------------
u1[20] += VDD    # VDD  - analog supply
u1[19] += VDD    # DVDD - digital supply
u1[10] += GND    # GND1 - analog ground
u1[16] += GND    # GND2 - analog ground
u1[21] += GND    # GND3 - analog ground
u1[15] += GND    # DGND - digital ground

# --- Decoupling capacitors (100 nF) ------------------------------------
c1 = C_0805(value="100nF")
c1[1] += u1[20]  # VDD
c1[2] += u1[10]  # GND

c2 = C_0805(value="100nF")
c2[1] += u1[19]  # DVDD
c2[2] += u1[15]  # DGND

# --- SPI interface -----------------------------------------------------
u1[11] += MOSI   # SDI  - SPI data input (MOSI)
u1[12] += SCLK   # SCLK - SPI clock input
u1[13] += CS     # CS   - SPI chip select (active low)
# SDO (pin 14) goes through the output RC filter below

# --- SPI chip select pull-up (10 k) ------------------------------------
r_cs = R_0805(value="10k")
VDD += r_cs[1]
CS  += r_cs[2]

# --- RTD connections (2-wire PT100) ------------------------------------
u1[7]  += RTDIN_p   # RTDIN+ - RTD input positive
u1[8]  += RTDIN_n   # RTDIN- - RTD input negative
u1[5]  += RTDIN_p   # FORCE+ - tied to RTDIN+ for 2-wire excitation
u1[9]  += RTDIN_n   # FORCE- - tied to RTDIN- for 2-wire excitation

# --- Reference resistor for PT100 (430 ohm) ----------------------------
r_ref = R_0805(value="430")
u1[2] += r_ref[1]   # REFIN+
u1[3] += r_ref[2]   # REFIN-

# --- Unused pins marked NC ---------------------------------------------
u1[1]  += NC   # BIAS
u1[4]  += NC   # ISENSOR
u1[6]  += NC   # FORCE2
u1[17] += NC   # NC
u1[18] += NC   # DRDY

# --- MISO output RC low-pass filter ------------------------------------
r_filt = R_0805(value="100")
u1[14] += r_filt[1]      # SDO -> series resistor
r_filt[2] += MISO        # resistor -> MISO net

c_filt = C_0805(value="100nF")
MISO   += c_filt[1]      # MISO -> filter cap
c_filt[2] += GND         # cap -> GND

ERC()
