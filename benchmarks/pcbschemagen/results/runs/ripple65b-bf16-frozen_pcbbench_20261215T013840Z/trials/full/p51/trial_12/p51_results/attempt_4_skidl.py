from skidl import *

# ============================================================
#  Nets
# ============================================================
# Primary (control) domain
vdd    = Net("VDD")        # 3.3V input
gnd    = Net("GND")
sclk   = Net("SCLK")
mosi   = Net("MOSI")
cs     = Net("CS")
miso   = Net("MISO")

# Secondary (isolated) domain
vdd_sec   = Net("VDD_SEC")
gnd_sec   = Net("GND_SEC")
sclk_sec  = Net("SCLK_SEC")
mosi_sec  = Net("MOSI_SEC")
cs_sec    = Net("CS_SEC")
vref_sec  = Net("VREF_SEC")

# Analog inputs
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# ============================================================
#  Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  Isolated DC-DC  (NXE1S0303MC)  3.3V -> 3.3V isolated
# ============================================================
dc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc[1]  += gnd        # -VIN
dc[3]  += vdd        # +VIN
dc[7]  += gnd_sec    # -VOUT
dc[8]  += vdd_sec    # +VOUT
dc[14] += NC         # NC

# Decoupling
c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vdd
c_dc_pri[2] += gnd

c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_sec
c_dc_sec[2] += gnd_sec

# ============================================================
#  Digital Isolator  (ISO7741)  3 SPI control signals
# ============================================================
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1]  += vdd        # Vcc1
iso[2]  += sclk       # INA
iso[3]  += mosi       # INB
iso[4]  += cs         # INC
iso[5]  += NC         # IND
iso[6]  += NC         # INE
iso[7]  += NC         # INF
iso[8]  += gnd        # GND1
iso[9]  += gnd_sec    # GND2
iso[10] += NC         # OUTF
iso[11] += NC         # OUTE
iso[12] += NC         # OUTD
iso[13] += cs_sec     # OUTC
iso[14] += mosi_sec   # OUTB
iso[15] += sclk_sec   # OUTA
iso[16] += vdd_sec    # Vcc2

# Decoupling
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vdd
c_iso_pri[2] += gnd

c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# ============================================================
#  Precision Reference  (REF3033)  on secondary side
# ============================================================
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_sec     # IN
ref[2] += vref_sec    # OUT
ref[3] += gnd_sec     # GND

c_ref = C_0805(value="100nF")
c_ref[1] += vdd_sec
c_ref[2] += gnd_sec

# ============================================================
#  4x ADS7042 ADCs  (secondary side)
# ============================================================
adc1 = Part("test", "ADS7042", footprint="test:ADS7042")
adc1[1] += vdd_sec    # DVDD
adc1[2] += sclk_sec   # SCLK
adc1[3] += miso       # SDO
adc1[4] += cs_sec     # CS
adc1[5] += gnd_sec    # AINM (single-ended)
adc1[6] += ain1       # AINP
adc1[7] += vref_sec   # AVDD
adc1[8] += gnd_sec    # GND

adc2 = Part("test", "ADS7042", footprint="test:ADS7042")
adc2[1] += vdd_sec
adc2[2] += sclk_sec
adc2[3] += miso
adc2[4] += cs_sec
adc2[5] += gnd_sec
adc2[6] += ain2
adc2[7] += vref_sec
adc2[8] += gnd_sec

adc3 = Part("test", "ADS7042", footprint="test:ADS7042")
adc3[1] += vdd_sec
adc3[2] += sclk_sec
adc3[3] += miso
adc3[4] += cs_sec
adc3[5] += gnd_sec
adc3[6] += ain3
adc3[7] += vref_sec
adc3[8] += gnd_sec

adc4 = Part("test", "ADS7042", footprint="test:ADS7042")
adc4[1] += vdd_sec
adc4[2] += sclk_sec
adc4[3] += miso
adc4[4] += cs_sec
adc4[5] += gnd_sec
adc4[6] += ain4
adc4[7] += vref_sec
adc4[8] += gnd_sec

# Decoupling for each ADC
for adc in (adc1, adc2, adc3, adc4):
    c = C_0805(value="100nF")
    c[1] += vdd_sec
    c[2] += gnd_sec

# ============================================================
#  SPI CS pull-up (10k to VDD on primary side)
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
