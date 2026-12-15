from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in = Net("CS")
miso_out = Net("MISO")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
# Isolated DC-DC Converter
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3] += vdd      # +VIN
dcdc[1] += gnd      # -VIN
dcdc[8] += vdd_iso  # +VOUT
dcdc[7] += gnd_iso  # -VOUT
dcdc[14] += NC      # NC pin

# Precision Reference (Secondary Side)
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso   # IN
ref[2] += vdd_iso   # OUT
ref[3] += gnd_iso   # GND

# Decoupling for Power/Ref
c_dcdc_p = C_0805(value="10uF")
c_dcdc_p[1] += vdd
c_dcdc_p[2] += gnd

c_dcdc_s = C_0805(value="10uF")
c_dcdc_s[1] += vdd_iso
c_dcdc_s[2] += gnd_iso

c_ref = C_0805(value="1uF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

# --- Digital Isolation ---
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd       # Vcc1
iso[8] += gnd       # GND1
iso[16] += vdd_iso  # Vcc2
iso[9] += gnd_iso   # GND2

# Signal Mapping (Primary -> Secondary)
iso[2] += sclk_in    # INA
iso[15] += sclk_iso  # OUTA
iso[3] += mosi_in    # INB
iso[14] += mosi_iso  # OUTB
iso[4] += cs_in      # INC
iso[13] += cs_iso    # OUTC

# Signal Mapping (Secondary -> Primary)
# Note: Using IND/OUTD as the MISO channel
iso[5] += miso_iso   # IND
iso[12] += miso_out  # OUTD

# Explicitly mark unused pins as NC for ERC
iso[6] += NC         # INE
iso[7] += NC         # INF
iso[11] += NC        # OUTE
iso[10] += NC        # OUTF

# CS Pull-up
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs_in

# Decoupling for Isolator
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd
c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

# --- ADCs ---
ain_nets = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso   # DVDD
    adc[7] += vdd_iso   # AVDD
    adc[8] += gnd_iso   # GND
    adc[2] += sclk_iso  # SCLK
    adc[4] += cs_iso    # CS
    adc[5] += gnd_iso   # AINM
    adc[6] += ain_nets[i] # AINP
    adc[3] += miso_iso  # SDO
    
    # Decoupling for each ADC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_iso
    c_dec[2] += gnd_iso

ERC()
