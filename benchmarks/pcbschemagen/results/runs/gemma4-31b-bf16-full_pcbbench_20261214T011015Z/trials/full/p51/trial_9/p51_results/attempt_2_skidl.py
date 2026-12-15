from skidl import *

# --- Nets Definition ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
miso = Net("MISO")
cs_nets = [Net(f"CS{i}") for i in range(1, 5)]

# Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vref = Net("VREF")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
miso_sec = Net("MISO_SEC")
cs_sec_nets = [Net(f"CS{i}_SEC") for i in range(1, 5)]

# Analog Inputs
ain_nets = [Net(f"AIN{i}") for i in range(1, 5)]

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (Isolated DC-DC) ---
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_sec  # +VOUT
iso_pwr[7] += gnd_sec  # -VOUT
iso_pwr[14] += NC

# DC-DC Decoupling
c_pwr_pri = C_0805(value="10uF")
c_pwr_pri[1] += vdd
c_pwr_pri[2] += gnd

c_pwr_sec = C_0805(value="10uF")
c_pwr_sec[1] += vdd_sec
c_pwr_sec[2] += gnd_sec

# --- Voltage Reference ---
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_sec
ref[2] += vref
ref[3] += gnd_sec

# Reference Decoupling
c_ref_in = C_0805(value="1uF")
c_ref_in[1] += vdd_sec
c_ref_in[2] += gnd_sec

c_ref_out = C_0805(value="1uF")
c_ref_out[1] += vref
c_ref_out[2] += gnd_sec

# --- Digital Isolator 1 (Pri -> Sec) ---
iso_spi_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_spi_tx[1] += vdd      # Vcc1
iso_spi_tx[8] += gnd      # GND1
iso_spi_tx[16] += vdd_sec # Vcc2
iso_spi_tx[9] += gnd_sec  # GND2

iso_spi_tx[2] += sclk      # INA -> OUTA
iso_spi_tx[15] += sclk_sec
iso_spi_tx[3] += mosi      # INB -> OUTB
iso_spi_tx[14] += mosi_sec
iso_spi_tx[4] += cs_nets[0] # INC -> OUTC
iso_spi_tx[13] += cs_sec_nets[0]
iso_spi_tx[5] += cs_nets[1] # IND -> OUTD
iso_spi_tx[12] += cs_sec_nets[1]
iso_spi_tx[6] += cs_nets[2] # INE -> OUTE
iso_spi_tx[11] += cs_sec_nets[2]
iso_spi_tx[7] += cs_nets[3] # INF -> OUTF
iso_spi_tx[10] += cs_sec_nets[3]

# --- Digital Isolator 2 (Sec -> Pri) ---
iso_spi_rx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_spi_rx[1] += vdd_sec   # Vcc1 (Side 1 = Secondary)
iso_spi_rx[8] += gnd_sec   # GND1
iso_spi_rx[16] += vdd      # Vcc2 (Side 2 = Primary)
iso_spi_rx[9] += gnd       # GND2

iso_spi_rx[2] += miso_sec  # INA -> OUTA
iso_spi_rx[15] += miso

# Mark all unused pins of iso_spi_rx as NC
iso_spi_rx[3] += NC  # INB
iso_spi_rx[4] += NC  # INC
iso_spi_rx[5] += NC  # IND
iso_spi_rx[6] += NC  # INE
iso_spi_rx[7] += NC  # INF
iso_spi_rx[10] += NC # OUTF
iso_spi_rx[11] += NC # OUTE
iso_spi_rx[12] += NC # OUTD
iso_spi_rx[13] += NC # OUTC
iso_spi_rx[14] += NC # OUTB

# Isolator Decoupling
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# --- ADCs ---
for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vref        # DVDD
    adc[7] += vref        # AVDD
    adc[8] += gnd_sec     # GND
    adc[2] += sclk_sec    # SCLK
    adc[4] += cs_sec_nets[i] # CS
    adc[6] += ain_nets[i] # AINP
    adc[5] += gnd_sec     # AINM
    adc[3] += miso_sec    # SDO
    
    # Decoupling for each ADC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vref
    c_dec[2] += gnd_sec

# --- Pull-ups for CS on Primary Side ---
for cs in cs_nets:
    r_pull = R_0805(value="10k")
    r_pull[1] += vdd
    r_pull[2] += cs

ERC()
