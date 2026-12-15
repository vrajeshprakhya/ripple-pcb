from skidl import *

# ============================================================
#  Isolated Hall-effect Line Current Sensing Circuit
#  LINE_IN  ->  shunt  ->  AMC1350 (isolated amp)  ->  ISNS_ISO
# ============================================================

# ---------- Nets ----------
line_in   = Net("LINE_IN")      # High-voltage line input (current path)
line_ret  = Net("LINE_RET")     # Line return / reference
isns_iso  = Net("ISNS_ISO")     # Isolated analog output (0-3.3V)

vdd_pri = Net("VDD_PRI")        # Primary-side 3.3V supply
gnd_pri = Net("GND_PRI")        # Primary-side ground
vdd_sec = Net("VDD_SEC")        # Isolated secondary 3.3V supply
gnd_sec = Net("GND_SEC")        # Isolated secondary ground

# ---------- Isolated 3.3V DC/DC supply (NXE1S0303MC) ----------
iso = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso[3]  += vdd_pri              # +VIN  (primary +3.3V)
iso[1]  += gnd_pri              # -VIN  (primary ground)
iso[8]  += vdd_sec              # +VOUT (isolated +3.3V)
iso[7]  += gnd_sec              # -VOUT (isolated ground)
iso[14] += NC                   # NC

# Decoupling for isolated DC/DC (primary side)
c_iso_pri = Part("test", "C", value="100nF", footprint="test:C_0805")
c_iso_pri[1] += vdd_pri
c_iso_pri[2] += gnd_pri

# Decoupling for isolated DC/DC (secondary side)
c_iso_sec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# ---------- Shunt resistor in the LINE_IN current path ----------
r_shunt = Part("test", "R", value="1k", footprint="test:R_0805")
line_in  += r_shunt[1]
r_shunt[2] += line_ret

# ---------- AMC1350 isolated amplifier ----------
# Integrated isolation barrier + input amp + output amp
amc = Part("test", "AMC1350", footprint="test:AMC1350")
amc[1] += vdd_pri               # VDD1  primary-side supply
amc[4] += gnd_pri               # GND1  primary-side ground
amc[2] += r_shunt[2]            # INP   shunt high side (line_in side)
amc[3] += line_ret              # INN   shunt low side (line return)
amc[8] += vdd_sec               # VDD2  isolated supply
amc[5] += gnd_sec               # GND2  isolated ground
amc[7] += isn_s_iso             # OUTP  -> ISNS_ISO
amc[6] += gnd_sec               # OUTN  -> GND2 (single-ended reference)

# Decoupling for AMC1350 (primary side)
c_amc_pri = Part("test", "C", value="100nF", footprint="test:C_0805")
c_amc_pri[1] += vdd_pri
c_amc_pri[2] += gnd_pri

# Decoupling for AMC1350 (secondary side)
c_amc_sec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_amc_sec[1] += vdd_sec
c_amc_sec[2] += gnd_sec

ERC()
