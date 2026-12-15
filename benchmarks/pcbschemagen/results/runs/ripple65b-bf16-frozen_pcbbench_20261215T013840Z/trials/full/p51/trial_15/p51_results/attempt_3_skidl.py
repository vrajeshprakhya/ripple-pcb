from skidl import *

# ============================================================
#  4-Channel Isolated Data Acquisition System
#  - 4x ADS7042 SAR ADCs (secondary/isolated side)
#  - ISO7741 SPI isolator (primary <-> secondary)
#  - NXE1S0303MC isolated 3.3V DC-DC
#  - REF3033 precision reference for ADC AVDD
# ============================================================

# ---------- Nets: Primary domain (host side) ----------
vdd     = Net("VDD")        # 3.3V input
gnd     = Net("GND")        # primary ground

# ---------- Nets: Secondary (isolated) domain ----------
vdd_iso = Net("VDD_ISO")    # isolated 3.3V from DC-DC
gnd_iso = Net("GND_ISO")    # isolated ground
vref    = Net("VREF_3V3")   # REF3033 output -> ADC AVDD

# ---------- Analog input nodes ----------
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# ---------- Primary-side SPI inputs ----------
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in   = Net("CS")

# ---------- Secondary-side (isolated) SPI ----------
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso   = Net("CS_ISO")

# ---------- Output ----------
miso = Net("MISO")

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  Isolated DC-DC: NXE1S0303MC  (3.3V -> 3.3V, 1W)
# ============================================================
dc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc[3]  += vdd       # +VIN  (primary +3.3V)
dc[1]  += gnd       # -VIN  (primary GND)
dc[8]  += vdd_iso   # +VOUT (secondary +3.3V)
dc[7]  += gnd_iso   # -VOUT (secondary GND)
dc[14] += NC        # NC pin

# ============================================================
#  Digital Isolator: ISO7741  (6-ch unidirectional)
#  Channels A/B/C: SCLK, MOSI, CS  (primary -> secondary)
# ============================================================
iso = Part("test", "ISO7741", footprint="test:ISO7741")
# Side 1 (primary)
iso[1]  += vdd       # Vcc1
iso[8]  += gnd       # GND1
iso[2]  += sclk_in   # INA
iso[3]  += mosi_in   # INB
iso[4]  += cs_in     # INC
# Side 2 (secondary)
iso[16] += vdd_iso   # Vcc2
iso[9]  += gnd_iso   # GND2
iso[15] += sclk_iso  # OUTA
iso[14] += mosi_iso  # OUTB
iso[13] += cs_iso    # OUTC
# Unused side-1 inputs (IND, INE, INF) -> NC
iso[5]  += NC
iso[6]  += NC
iso[7]  += NC
# Unused side-2 outputs (OUTF, OUTE, OUTD) -> NC
iso[10] += NC
iso[11] += NC
iso[12] += NC

# ============================================================
#  Precision Reference: REF3033  (3.3V, drives ADC AVDD)
# ============================================================
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso   # IN
ref[2] += vref      # OUT (3.3V precision)
ref[3] += gnd_iso   # GND

# ============================================================
#  Channel 1 ADC
# ============================================================
adc1 = Part("test", "ADS7042", footprint="test:ADS7042")
adc1[1] += vdd_iso   # DVDD
adc1[2] += sclk_iso  # SCLK
adc1[3] += miso      # SDO -> MISO output
adc1[4] += cs_iso    # CS
adc1[5] += gnd_iso   # AINM (single-ended -> GND)
adc1[6] += ain1      # AINP
adc1[7] += vref      # AVDD (precision reference)
adc1[8] += gnd_iso   # GND

# ============================================================
#  Channel 2 ADC
# ============================================================
adc2 = Part("test", "ADS7042", footprint="test:ADS7042")
adc2[1] += vdd_iso
adc2[2] += sclk_iso
adc2[3] += miso
adc2[4] += cs_iso
adc2[5] += gnd_iso
adc2[6] += ain2
adc2[7] += vref
adc2[8] += gnd_iso

# ============================================================
#  Channel 3 ADC
# ============================================================
adc3 = Part("test", "ADS7042", footprint="test:ADS7042")
adc3[1] += vdd_iso
adc3[2] += sclk_iso
adc3[3] += miso
adc3[4] += cs_iso
adc3[5] += gnd_iso
adc3[6] += ain3
adc3[7] += vref
adc3[8] += gnd_iso

# ============================================================
#  Channel 4 ADC
# ============================================================
adc4 = Part("test", "ADS7042", footprint="test:ADS7042")
adc4[1] += vdd_iso
adc4[2] += sclk_iso
adc4[3] += miso
adc4[4] += cs_iso
adc4[5] += gnd_iso
adc4[6] += ain4
adc4[7] += vref
adc4[8] += gnd_iso

# ============================================================
#  Decoupling capacitors (100nF on every IC supply)
# ============================================================
# Isolated DC-DC primary side
c_dc  = C_0805(value="100nF")
c_dc[1] += vdd
c_dc[2] += gnd

# Isolator side 1
c_iso = C_0805(value="100nF")
c_iso[1] += vdd
c_iso[2] += gnd

# Precision reference supply (secondary)
c_ref = C_0805(value="100nF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

# NEW: decoupling on REF3033 OUT (VREF_3V3 rail)
c_refout = C_0805(value="100nF")
c_refout[1] += vref
c_refout[2] += gnd_iso

# ADC 1
c1 = C_0805(value="100nF")
c1[1] += vdd_iso
c1[2] += gnd_iso

# ADC 2
c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

# ADC 3
c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

# ADC 4
c4 = C_0805(value="100nF")
c4[1] += vdd_iso
c4[2] += gnd_iso

ERC()
