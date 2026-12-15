from skidl import *

# --- Nets Definition ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
miso = Net("MISO")
cs1 = Net("CS1")
cs2 = Net("CS2")
cs3 = Net("CS3")
cs4 = Net("CS4")

# Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
miso_sec = Net("MISO_SEC")
cs1_sec = Net("CS1_SEC")
cs2_sec = Net("CS2_SEC")
cs3_sec = Net("CS3_SEC")
cs4_sec = Net("CS4_SEC")
vref_sec = Net("VREF_SEC")

# Input signals
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd       # +VIN
iso_pwr[1] += gnd       # -VIN
iso_pwr[8] += vdd_sec   # +VOUT
iso_pwr[7] += gnd_sec   # -VOUT
iso_pwr[14] += NC       # NC

ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_sec      # IN
ref1[2] += vref_sec     # OUT
ref1[3] += gnd_sec      # GND
cref = C_0805(value="100nF")
cref[1] += vdd_sec
cref[2] += gnd_sec

# --- Digital Isolation ---
# U1: Primary to Secondary (SCLK, MOSI, CS1-4)
iso_dig1 = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig1[1] += vdd       # Vcc1
iso_dig1[8] += gnd       # GND1
iso_dig1[16] += vdd_sec  # Vcc2
iso_dig1[9] += gnd_sec   # GND2
iso_dig1[2] += sclk      # INA
iso_dig1[15] += sclk_sec # OUTA
iso_dig1[3] += mosi      # INB
iso_dig1[14] += mosi_sec # OUTB
iso_dig1[4] += cs1       # INC
iso_dig1[13] += cs1_sec  # OUTC
iso_dig1[5] += cs2       # IND
iso_dig1[12] += cs2_sec  # OUTD
iso_dig1[6] += cs3       # INE
iso_dig1[11] += cs3_sec  # OUTE
iso_dig1[7] += cs4       # INF
iso_dig1[10] += cs4_sec  # OUTF

# U2: Secondary to Primary (MISO)
iso_dig2 = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig2[1] += vdd       # Vcc1
iso_dig2[8] += gnd       # GND1
iso_dig2[16] += vdd_sec  # Vcc2
iso_dig2[9] += gnd_sec   # GND2
iso_dig2[2] += miso_sec  # INA
iso_dig2[15] += miso     # OUTA
# Mark all other pins as NC to satisfy ERC
iso_dig2[3] += NC        # INB
iso_dig2[4] += NC        # INC
iso_dig2[5] += NC        # IND
iso_dig2[6] += NC        # INE
iso_dig2[7] += NC        # INF
iso_dig2[10] += NC       # OUTF
iso_dig2[11] += NC       # OUTE
iso_dig2[12] += NC       # OUTD
iso_dig2[13] += NC       # OUTC
iso_dig2[14] += NC       # OUTB

# Decoupling for isolators
c_iso1_p = C_0805(value="100nF")
c_iso1_p[1] += vdd
c_iso1_p[2] += gnd
c_iso1_s = C_0805(value="100nF")
c_iso1_s[1] += vdd_sec
c_iso1_s[2] += gnd_sec

c_iso2_p = C_0805(value="100nF")
c_iso2_p[1] += vdd
c_iso2_p[2] += gnd
c_iso2_s = C_0805(value="100nF")
c_iso2_s[1] += vdd_sec
c_iso2_s[2] += gnd_sec

# --- ADCs ---
def add_adc(ain_net, cs_net):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec    # DVDD
    adc[7] += vref_sec   # AVDD
    adc[8] += gnd_sec    # GND
    adc[2] += sclk_sec   # SCLK
    adc[4] += cs_net     # CS
    adc[6] += ain_net    # AINP
    adc[5] += gnd_sec    # AINM
    adc[3] += miso_sec   # SDO
    
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    return adc

adc1 = add_adc(ain1, cs1_sec)
adc2 = add_adc(ain2, cs2_sec)
adc3 = add_adc(ain3, cs3_sec)
adc4 = add_adc(ain4, cs4_sec)

# --- Pull-ups for CS on Primary Side ---
for net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += net

ERC()
