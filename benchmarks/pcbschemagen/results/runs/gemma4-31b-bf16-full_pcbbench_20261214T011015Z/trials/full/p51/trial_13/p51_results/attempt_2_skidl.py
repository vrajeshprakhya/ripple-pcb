from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs1 = Net("CS1")
cs2 = Net("CS2")
cs3 = Net("CS3")
cs4 = Net("CS4")
miso = Net("MISO")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
cs1_sec = Net("CS1_SEC")
cs2_sec = Net("CS2_SEC")
cs3_sec = Net("CS3_SEC")
cs4_sec = Net("CS4_SEC")
miso_sec = Net("MISO_SEC")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated Power ---
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_sec  # +VOUT
iso_pwr[7] += gnd_sec  # -VOUT
iso_pwr[14] += NC

# --- Voltage Reference (Secondary Side) ---
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_sec      # IN
ref[3] += gnd_sec      # GND
ref_out = Net("VREF")
ref[2] += ref_out

# --- Digital Isolator TX (Primary -> Secondary) ---
iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_tx[1] += vdd       # Vcc1
iso_tx[8] += gnd       # GND1
iso_tx[16] += vdd_sec  # Vcc2
iso_tx[9] += gnd_sec   # GND2

# Map 6 channels for SPI control
iso_tx[2] += sclk      # INA -> OUTA
iso_tx[3] += mosi      # INB -> OUTB
iso_tx[4] += cs1       # INC -> OUTC
iso_tx[5] += cs2       # IND -> OUTD
iso_tx[6] += cs3       # INE -> OUTE
iso_tx[7] += cs4       # INF -> OUTF

iso_tx[15] += sclk_sec # OUTA
iso_tx[14] += mosi_sec # OUTB
iso_tx[13] += cs1_sec  # OUTC
iso_tx[12] += cs2_sec  # OUTD
iso_tx[11] += cs3_sec  # OUTE
iso_tx[10] += cs4_sec  # OUTF

# --- Digital Isolator RX (Secondary -> Primary) ---
iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_rx[1] += vdd       # Vcc1
iso_rx[8] += gnd       # GND1
iso_rx[16] += vdd_sec  # Vcc2
iso_rx[9] += gnd_sec   # GND2

# Only use channel A for MISO
iso_rx[2] += miso_sec  # INA
iso_rx[15] += miso     # OUTA

# Mark all other pins NC to satisfy ERC
iso_rx[3] += NC        # INB
iso_rx[4] += NC        # INC
iso_rx[5] += NC        # IND
iso_rx[6] += NC        # INE
iso_rx[7] += NC        # INF
iso_rx[10] += NC       # OUTF
iso_rx[11] += NC       # OUTE
iso_rx[12] += NC       # OUTD
iso_rx[13] += NC       # OUTC
iso_rx[14] += NC       # OUTB

# --- ADCs ---
adcs = []
ain_nets = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
cs_sec_nets = [cs1_sec, cs2_sec, cs3_sec, cs4_sec]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec    # DVDD
    adc[7] += vdd_sec    # AVDD
    adc[8] += gnd_sec    # GND
    adc[2] += sclk_sec   # SCLK
    adc[3] += miso_sec   # SDO
    adc[4] += cs_sec_nets[i] # CS
    adc[5] += gnd_sec    # AINM
    adc[6] += ain_nets[i] # AINP
    adcs.append(adc)

# --- Passives ---
# Decoupling for Power and Isolators
C_0805(value="100nF")[1] += vdd
C_0805(value="100nF")[2] += gnd

C_0805(value="100nF")[1] += vdd_sec
C_0805(value="100nF")[2] += gnd_sec

C_0805(value="100nF")[1] += vdd_sec
C_0805(value="100nF")[2] += gnd_sec

# Reference Decoupling
C_0805(value="100nF")[1] += vdd_sec
C_0805(value="100nF")[2] += gnd_sec

# CS Pull-ups (Primary Side)
for cs_net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

# ADC Decoupling
for adc in adcs:
    c_adc = C_0805(value="100nF")
    c_adc[1] += vdd_sec
    c_adc[2] += gnd_sec

ERC()
