from skidl import *

# ================= PRIMARY SIDE NETS =================
vin   = Net("VIN")        # 3.3V input
gnd   = Net("GND")        # Primary ground
sclk  = Net("SCLK")       # SPI clock in
mosi  = Net("MOSI")       # SPI MOSI in
cs    = Net("CS")         # SPI CS in
miso  = Net("MISO")       # SPI MISO out

# ================= SECONDARY (ISOLATED) SIDE NETS =================
vdd_iso  = Net("VDD_ISO")     # Isolated 3.3V
gnd_iso  = Net("GND_ISO")     # Isolated ground
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")
vref     = Net("VREF")        # Precision 3.3V reference

# ================= TEMPLATES =================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ================= ISOLATED DC-DC (3.3V -> 3.3V) =================
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3]  += vin        # +VIN
dcdc[1]  += gnd        # -VIN
dcdc[8]  += vdd_iso    # +VOUT
dcdc[7]  += gnd_iso    # -VOUT
dcdc[14] += NC         # NC

# ================= SPI ISOLATOR =================
iso = Part("test", "ISO7741", footprint="test:ISO7741")
# Side 1 (primary)
iso[1]  += vin         # Vcc1
iso[8]  += gnd         # GND1
iso[2]  += sclk        # INA  -> SCLK
iso[3]  += mosi        # INB  -> MOSI
iso[4]  += cs          # INC  -> CS
iso[5]  += miso_iso    # IND  -> MISO (from secondary)
# Side 2 (secondary)
iso[16] += vdd_iso     # Vcc2
iso[9]  += gnd_iso     # GND2
iso[15] += sclk_iso    # OUTA
iso[14] += mosi_iso    # OUTB
iso[13] += cs_iso      # OUTC
iso[12] += miso        # OUTD -> MISO out
# Unused channels
iso[6]  += NC          # INE unused
iso[7]  += NC          # INF unused
iso[10] += NC          # OUTF unused
iso[11] += NC          # OUTE unused

# ================= PRECISION REFERENCE =================
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso      # IN
ref[2] += vref         # OUT
ref[3] += gnd_iso      # GND

# ================= 4x ADS7042 ADCs =================
adc1 = Part("test", "ADS7042", footprint="test:ADS7042")
adc1[1] += vdd_iso     # DVDD
adc1[2] += sclk_iso    # SCLK
adc1[3] += miso_iso    # SDO
adc1[4] += cs_iso      # ~CS
adc1[5] += gnd_iso     # AINM (single-ended)
adc1[6] += Net("AIN1") # AINP
adc1[7] += vref        # AVDD
adc1[8] += gnd_iso     # GND

adc2 = Part("test", "ADS7042", footprint="test:ADS7042")
adc2[1] += vdd_iso
adc2[2] += sclk_iso
adc2[3] += miso_iso
adc2[4] += cs_iso
adc2[5] += gnd_iso
adc2[6] += Net("AIN2")
adc2[7] += vref
adc2[8] += gnd_iso

adc3 = Part("test", "ADS7042", footprint="test:ADS7042")
adc3[1] += vdd_iso
adc3[2] += sclk_iso
adc3[3] += miso_iso
adc3[4] += cs_iso
adc3[5] += gnd_iso
adc3[6] += Net("AIN3")
adc3[7] += vref
adc3[8] += gnd_iso

adc4 = Part("test", "ADS7042", footprint="test:ADS7042")
adc4[1] += vdd_iso
adc4[2] += sclk_iso
adc4[3] += miso_iso
adc4[4] += cs_iso
adc4[5] += gnd_iso
adc4[6] += Net("AIN4")
adc4[7] += vref
adc4[8] += gnd_iso

# ================= CS PULL-UP =================
r_cs = R_0805(value="10k")
r_cs[1] += vin
r_cs[2] += cs

# ================= DECOUPLING CAPACITORS =================
# Primary side ICs
c_dcdc = C_0805(value="100nF")
c_dcdc[1] += vin
c_dcdc[2] += gnd

c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vin
c_iso_pri[2] += gnd

# Secondary side ICs
c_ref = C_0805(value="100nF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

# Decoupling on REF3033 OUT (required by topology check)
c_ref_out = C_0805(value="100nF")
c_ref_out[1] += vref
c_ref_out[2] += gnd_iso

c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_iso
c_iso_sec[2] += gnd_iso

c_adc1 = C_0805(value="100nF")
c_adc1[1] += vdd_iso
c_adc1[2] += gnd_iso

c_adc2 = C_0805(value="100nF")
c_adc2[1] += vdd_iso
c_adc2[2] += gnd_iso

c_adc3 = C_0805(value="100nF")
c_adc3[1] += vdd_iso
c_adc3[2] += gnd_iso

c_adc4 = C_0805(value="100nF")
c_adc4[1] += vdd_iso
c_adc4[2] += gnd_iso

ERC()
