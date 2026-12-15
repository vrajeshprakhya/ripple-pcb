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
# Isolated DC-DC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd       # +VIN
iso_pwr[1] += gnd       # -VIN
iso_pwr[8] += vdd_sec   # +VOUT
iso_pwr[7] += gnd_sec   # -VOUT
iso_pwr[14] += NC       # NC

# Precision Reference on Secondary Side
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_sec      # IN
ref1[2] += vref_sec     # OUT
ref1[3] += gnd_sec      # GND
cref = C_0805(value="100nF")
cref[1] += vdd_sec
cref[2] += gnd_sec

# --- Digital Isolation ---
# ISO7741: 6-channel unidirectional
# Side 1 (Primary) -> Side 2 (Secondary)
iso_dig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig[1] += vdd       # Vcc1
iso_dig[8] += gnd       # GND1
iso_dig[16] += vdd_sec  # Vcc2
iso_dig[9] += gnd_sec   # GND2

# Mapping:
# INA(2)->OUTA(15): SCLK
# INB(3)->OUTB(14): MOSI
# INC(4)->OUTC(13): CS1
# IND(5)->OUTD(12): CS2
# INE(6)->OUTE(11): CS3
# INF(7)->OUTF(10): CS4
iso_dig[2] += sclk
iso_dig[15] += sclk_sec

iso_dig[3] += mosi
iso_dig[14] += mosi_sec

iso_dig[4] += cs1
iso_dig[13] += cs1_sec

iso_dig[5] += cs2
iso_dig[12] += cs2_sec

iso_dig[6] += cs3
iso_dig[11] += cs3_sec

iso_dig[7] += cs4
iso_dig[10] += cs4_sec

# MISO is handled by the ADCs on secondary side and passed back. 
# Note: ISO7741 is unidirectional. To get MISO back, we would normally need 
# another isolator or a bidirectional one. However, based on the provided 
# components, we use the available channels. 
# Since ISO7741 is 6-ch unidirectional, and we used 6 for SCLK, MOSI, CS1-4,
# we need a second ISO7741 for MISO.
iso_miso = Part("test", "ISO7741", footprint="test:ISO7741")
iso_miso[1] += vdd
iso_miso[8] += gnd
iso_miso[16] += vdd_sec
iso_miso[9] += gnd_sec
iso_miso[2] += miso_sec # INA
iso_miso[15] += miso    # OUTA

# Decoupling for isolators
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# --- ADCs ---
def add_adc(index, ain_net, cs_net):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec    # DVDD
    adc[7] += vref_sec   # AVDD
    adc[8] += gnd_sec    # GND
    adc[2] += sclk_sec   # SCLK
    adc[4] += cs_net     # CS
    adc[6] += ain_net    # AINP
    adc[5] += gnd_sec    # AINM
    adc[3] += miso_sec   # SDO
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    return adc

adc1 = add_adc(1, ain1, cs1_sec)
adc2 = add_adc(2, ain2, cs2_sec)
adc3 = add_adc(3, ain3, cs3_sec)
adc4 = add_adc(4, ain4, cs4_sec)

# --- Pull-ups for CS on Primary Side ---
cs_nets = [cs1, cs2, cs3, cs4]
for net in cs_nets:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += net

ERC()
