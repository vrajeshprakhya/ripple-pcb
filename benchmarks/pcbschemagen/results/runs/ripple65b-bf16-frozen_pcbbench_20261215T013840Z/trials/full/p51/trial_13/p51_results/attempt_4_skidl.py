from skidl import *

# ============================================================
# 4-Channel Isolated Data Acquisition System
#   - 4x ADS7042 (12-bit SAR ADC, isolated side)
#   - 1x ISO7741 (SPI digital isolator)
#   - 1x NXE1S0303MC (isolated 3.3V -> 3.3V DC-DC)
#   - 1x REF3033 (precision 3.3V reference)
# ============================================================

# ---------- Nets: Primary (non-isolated) domain ----------
vin_33 = Net("VDD")           # 3.3V input supply
gnd    = Net("GND")           # Primary ground

sclk   = Net("SCLK")          # SPI clock input
mosi   = Net("MOSI")          # SPI MOSI input
cs     = Net("CS")            # SPI chip-select input
miso   = Net("MISO")          # SPI MISO output

ain1   = Net("AIN1")          # Analog input 1
ain2   = Net("AIN2")          # Analog input 2
ain3   = Net("AIN3")          # Analog input 3
ain4   = Net("AIN4")          # Analog input 4

# ---------- Nets: Isolated (secondary) domain ----------
vdd_iso = Net("VDD_ISO")      # Isolated 3.3V rail
gnd_iso = Net("GND_ISO")      # Isolated ground
sclk_iso = Net("SCLK_ISO")    # Isolated SPI clock
mosi_iso = Net("MOSI_ISO")    # Isolated SPI MOSI
cs_iso   = Net("CS_ISO")      # Isolated SPI chip-select

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated DC-DC converter: NXE1S0303MC (3.3V -> 3.3V, 1W)
# ============================================================
dc1 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc1[1]  += gnd        # -VIN  (primary negative)
dc1[3]  += vin_33     # +VIN  (primary positive)
dc1[7]  += gnd_iso    # -VOUT (secondary negative / isolated GND)
dc1[8]  += vdd_iso    # +VOUT (secondary positive / isolated 3.3V)
dc1[14] += NC         # NC pin

# Decoupling for DC-DC (primary side)
c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vin_33
c_dc_pri[2] += gnd

# Decoupling for DC-DC (secondary side)
c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_iso
c_dc_sec[2] += gnd_iso

# ============================================================
# SPI digital isolator: ISO7741 (6-ch unidirectional)
#   Side 1 (pins 1-8): primary logic
#   Side 2 (pins 9-16): isolated logic
# ============================================================
iso1 = Part("test", "ISO7741", footprint="test:ISO7741")

# Side 1 supplies / grounds
iso1[1] += vin_33     # Vcc1
iso1[8] += gnd        # GND1

# Inputs (primary side)
iso1[2] += sclk       # INA
iso1[3] += mosi       # INB
iso1[4] += cs         # INC

# Side 2 supplies / grounds
iso1[9]  += gnd_iso   # GND2
iso1[16] += vdd_iso   # Vcc2

# Outputs (isolated side)
iso1[15] += sclk_iso  # OUTA
iso1[14] += mosi_iso  # OUTB
iso1[13] += cs_iso    # OUTC

# Unused channels -> NC
iso1[5]  += NC        # IND
iso1[6]  += NC        # INE
iso1[7]  += NC        # INF
iso1[10] += NC        # OUTF
iso1[11] += NC        # OUTE
iso1[12] += NC        # OUTD

# Decoupling for isolator (primary side)
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vin_33
c_iso_pri[2] += gnd

# Decoupling for isolator (secondary side)
c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_iso
c_iso_sec[2] += gnd_iso

# ============================================================
# Precision reference: REF3033 (3.3V)
# ============================================================
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vin_33             # IN  (3.5V-5.5V nominal)
ref1[2] += Net("REF_3V3")     # OUT (precision 3.3V reference)
ref1[3] += gnd                # GND

# Decoupling for reference
c_ref = C_0805(value="100nF")
c_ref[1] += vin_33
c_ref[2] += gnd

# ============================================================
# SPI chip-select pull-up (10k to VDD, defines idle-high)
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vin_33
r_cs[2] += cs

# ============================================================
# 4x ADS7042 ADCs on the isolated side
#   All share SCLK / MOSI / CS / MISO (single SPI bus)
#   Each ADC has its own analog input (AINP)
# ============================================================

# ---- ADC #1 ----
ads1 = Part("test", "ADS7042", footprint="test:ADS7042")
ads1[1] += vdd_iso    # DVDD
ads1[2] += sclk_iso   # SCLK
ads1[3] += miso       # SDO  (MISO)
ads1[4] += cs_iso     # CS   (active low)
ads1[5] += gnd_iso    # AINM (single-ended -> GND)
ads1[6] += ain1       # AINP
ads1[7] += vdd_iso    # AVDD
ads1[8] += gnd_iso    # GND
c_ads1 = C_0805(value="100nF")   # decoupling
c_ads1[1] += vdd_iso
c_ads1[2] += gnd_iso

# ---- ADC #2 ----
ads2 = Part("test", "ADS7042", footprint="test:ADS7042")
ads2[1] += vdd_iso
ads2[2] += sclk_iso
ads2[3] += miso
ads2[4] += cs_iso
ads2[5] += gnd_iso
ads2[6] += ain2
ads2[7] += vdd_iso
ads2[8] += gnd_iso
c_ads2 = C_0805(value="100nF")
c_ads2[1] += vdd_iso
c_ads2[2] += gnd_iso

# ---- ADC #3 ----
ads3 = Part("test", "ADS7042", footprint="test:ADS7042")
ads3[1] += vdd_iso
ads3[2] += sclk_iso
ads3[3] += miso
ads3[4] += cs_iso
ads3[5] += gnd_iso
ads3[6] += ain3
ads3[7] += vdd_iso
ads3[8] += gnd_iso
c_ads3 = C_0805(value="100nF")
c_ads3[1] += vdd_iso
c_ads3[2] += gnd_iso

# ---- ADC #4 ----
ads4 = Part("test", "ADS7042", footprint="test:ADS7042")
ads4[1] += vdd_iso
ads4[2] += sclk_iso
ads4[3] += miso
ads4[4] += cs_iso
ads4[5] += gnd_iso
ads4[6] += ain4
ads4[7] += vdd_iso
ads4[8] += gnd_iso
c_ads4 = C_0805(value="100nF")
c_ads4[1] += vdd_iso
c_ads4[2] += gnd_iso

# ============================================================
# Electrical Rule Check
# ============================================================
ERC()
