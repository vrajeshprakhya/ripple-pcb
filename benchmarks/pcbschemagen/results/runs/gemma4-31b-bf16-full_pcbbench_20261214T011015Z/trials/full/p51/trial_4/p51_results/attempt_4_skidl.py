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

# Analog Inputs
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

# Precision Reference
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_sec      # IN
ref1[2] += vref_sec     # OUT
ref1[3] += gnd_sec      # GND
cref = C_0805(value="100nF")
cref[1] += vdd_sec
cref[2] += gnd_sec

# --- Digital Isolation ---
# ISO_TX: Primary -> Secondary
iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_tx[1] += vdd        # Vcc1
iso_tx[8] += gnd        # GND1
iso_tx[16] += vdd_sec   # Vcc2
iso_tx[9] += gnd_sec    # GND2

iso_tx[2] += sclk       # INA -> OUTA
iso_tx[15] += sclk_sec
iso_tx[3] += mosi       # INB -> OUTB
iso_tx[14] += mosi_sec
iso_tx[4] += cs1        # INC -> OUTC
iso_tx[13] += cs1_sec
iso_tx[5] += cs2        # IND -> OUTD
iso_tx[12] += cs2_sec
iso_tx[6] += cs3        # INE -> OUTE
iso_tx[11] += cs3_sec
iso_tx[7] += cs4        # INF -> OUTF
iso_tx[10] += cs4_sec

# ISO_RX: Secondary -> Primary (MISO)
iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_rx[1] += vdd        # Vcc1
iso_rx[8] += gnd        # GND1
iso_rx[16] += vdd_sec   # Vcc2
iso_rx[9] += gnd_sec    # GND2

iso_rx[2] += miso_sec   # INA -> OUTA
iso_rx[15] += miso

# Mark unused pins on ISO_RX as NC to satisfy ERC
iso_rx[3] += NC         # INB
iso_rx[4] += NC         # INC
iso_rx[5] += NC         # IND
iso_rx[6] += NC         # INE
iso_rx[7] += NC         # INF
iso_rx[14] += NC        # OUTB
iso_rx[13] += NC        # OUTC
iso_rx[12] += NC        # OUTD
iso_rx[11] += NC        # OUTE
iso_rx[10] += NC        # OUTF

# Decoupling for isolators
c_iso_tx1 = C_0805(value="100nF")
c_iso_tx1[1] += vdd
c_iso_tx1[2] += gnd
c_iso_tx2 = C_0805(value="100nF")
c_iso_tx2[1] += vdd_sec
c_iso_tx2[2] += gnd_sec

c_iso_rx1 = C_0805(value="100nF")
c_iso_rx1[1] += vdd
c_iso_rx1[2] += gnd
c_iso_rx2 = C_0805(value="100nF")
c_iso_rx2[1] += vdd_sec
c_iso_rx2[2] += gnd_sec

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
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    return adc

adc1 = add_adc(ain1, cs1_sec)
adc2 = add_adc(ain2, cs2_sec)
adc3 = add_adc(ain3, cs3_sec)
adc4 = add_adc(ain4, cs4_sec)

# --- Pull-ups for CS on Primary Side ---
for cs_net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

ERC()
