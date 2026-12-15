from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs1_in = Net("CS1")
cs2_in = Net("CS2")
cs3_in = Net("CS3")
cs4_in = Net("CS4")
miso_out = Net("MISO")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
cs1_iso = Net("CS1_ISO")
cs2_iso = Net("CS2_ISO")
cs3_iso = Net("CS3_ISO")
cs4_iso = Net("CS4_ISO")
miso_iso = Net("MISO_ISO")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
# Isolated DC-DC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_iso  # +VOUT
iso_pwr[7] += gnd_iso  # -VOUT
iso_pwr[14] += NC      # NC pin

# Voltage Reference (Secondary Side)
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso      # IN
ref[3] += gnd_iso      # GND
ref[2] += vdd_iso      # OUT (Reference)

# Decoupling
c_pwr1 = C_0805(value="10uF")
c_pwr1[1] += vdd
c_pwr1[2] += gnd

c_pwr2 = C_0805(value="10uF")
c_pwr2[1] += vdd_iso
c_pwr2[2] += gnd_iso

c_ref = C_0805(value="100nF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

# --- Isolation ---
# ISO1: Primary to Secondary (SCLK, MOSI, CS1-4)
iso1 = Part("test", "ISO7741", footprint="test:ISO7741")
iso1[1] += vdd
iso1[8] += gnd
iso1[16] += vdd_iso
iso1[9] += gnd_iso

iso1[2] += sclk_in      # INA -> OUTA
iso1[15] += sclk_iso

iso1[3] += mosi_in      # INB -> OUTB
iso1[14] += NC          # ADS7042 doesn't use MOSI, mark output NC

iso1[4] += cs1_in       # INC -> OUTC
iso1[13] += cs1_iso

iso1[5] += cs2_in       # IND -> OUTD
iso1[12] += cs2_iso

iso1[6] += cs3_in       # INE -> OUTE
iso1[11] += cs3_iso

iso1[7] += cs4_in       # INF -> OUTF
iso1[10] += cs4_iso

# ISO2: Secondary to Primary (MISO)
iso2 = Part("test", "ISO7741", footprint="test:ISO7741")
iso2[1] += vdd
iso2[8] += gnd
iso2[16] += vdd_iso
iso2[9] += gnd_iso

iso2[2] += miso_iso     # INA -> OUTA
iso2[15] += miso_out

# Mark all unused pins of ISO2 as NC to satisfy ERC
iso2[3] += NC # INB
iso2[4] += NC # INC
iso2[5] += NC # IND
iso2[6] += NC # INE
iso2[7] += NC # INF
iso2[10] += NC # OUTF
iso2[11] += NC # OUTE
iso2[12] += NC # OUTD
iso2[13] += NC # OUTC
iso2[14] += NC # OUTB

# Decoupling for Isolators
for iso in [iso1, iso2]:
    c_p = C_0805(value="100nF")
    c_p[1] += vdd
    c_p[2] += gnd
    c_s = C_0805(value="100nF")
    c_s[1] += vdd_iso
    c_s[2] += gnd_iso

# --- ADCs ---
adc_inputs = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
adc_cs_nets = [cs1_iso, cs2_iso, cs3_iso, cs4_iso]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso    # DVDD
    adc[7] += vdd_iso    # AVDD
    adc[8] += gnd_iso    # GND
    adc[2] += sclk_iso   # SCLK
    adc[4] += adc_cs_nets[i] # CS
    adc[6] += adc_inputs[i]  # AINP
    adc[5] += gnd_iso    # AINM
    adc[3] += miso_iso   # SDO
    
    # Decoupling for each ADC
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso
    
    # Pull-up for CS
    r_cs = R_0805(value="10k")
    r_cs[1] += vdd_iso
    r_cs[2] += adc_cs_nets[i]

ERC()
