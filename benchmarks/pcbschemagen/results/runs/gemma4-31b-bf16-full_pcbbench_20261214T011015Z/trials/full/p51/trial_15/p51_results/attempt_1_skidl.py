from skidl import *

# Define Nets - Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in = Net("CS")
miso_out = Net("MISO")

# Define Nets - Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
cs_sec = Net("CS_SEC")
miso_sec = Net("MISO_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Power
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[1] += gnd        # -VIN
iso_pwr[3] += vdd        # +VIN
iso_pwr[7] += gnd_sec    # -VOUT
iso_pwr[8] += vdd_sec    # +VOUT
iso_pwr[14] += NC        # NC

# Precision Reference (on secondary side)
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_sec       # IN
ref1[2] += vdd_sec       # OUT (Providing reference to the rail)
ref1[3] += gnd_sec       # GND

# Digital Isolator
iso_dig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig[1] += vdd        # Vcc1
iso_dig[8] += gnd        # GND1
iso_dig[16] += vdd_sec   # Vcc2
iso_dig[9] += gnd_sec    # GND2

# Mapping SPI Signals
# Primary -> Secondary
iso_dig[2] += sclk_in     # INA -> OUTA
iso_dig[15] += sclk_sec
iso_dig[3] += mosi_in     # INB -> OUTB
iso_dig[14] += mosi_sec
iso_dig[4] += cs_in       # INC -> OUTC
iso_dig[13] += cs_sec

# Secondary -> Primary
iso_dig[5] += miso_sec    # IND -> OUTD
iso_dig[12] += miso_out

# Unused Isolator Channels
iso_dig[6] += NC          # INE
iso_dig[11] += NC         # OUTE
iso_dig[7] += NC          # INF
iso_dig[10] += NC         # OUTF

# SPI CS Pull-up (Primary side)
r_cs_pu = R_0805(value="10k")
vdd += r_cs_pu[1]
cs_in += r_cs_pu[2]

# 4-Channel ADC Section
ain_nets = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec     # DVDD
    adc[7] += vdd_sec     # AVDD
    adc[8] += gnd_sec     # GND
    adc[2] += sclk_sec    # SCLK
    adc[4] += cs_sec      # CS
    adc[6] += ain_nets[i] # AINP
    adc[5] += gnd_sec     # AINM
    adc[3] += miso_sec    # SDO (Tied together for this simple model)
    
    # Decoupling for each ADC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

# Decoupling for other ICs
c_iso_pwr1 = C_0805(value="100nF")
c_iso_pwr1[1] += vdd
c_iso_pwr1[2] += gnd

c_iso_pwr2 = C_0805(value="100nF")
c_iso_pwr2[1] += vdd_sec
c_iso_pwr2[2] += gnd_sec

c_iso_dig1 = C_0805(value="100nF")
c_iso_dig1[1] += vdd
c_iso_dig1[2] += gnd

c_iso_dig2 = C_0805(value="100nF")
c_iso_dig2[1] += vdd_sec
c_iso_dig2[2] += gnd_sec

c_ref_dec = C_0805(value="100nF")
c_ref_dec[1] += vdd_sec
c_ref_dec[2] += gnd_sec

ERC()
