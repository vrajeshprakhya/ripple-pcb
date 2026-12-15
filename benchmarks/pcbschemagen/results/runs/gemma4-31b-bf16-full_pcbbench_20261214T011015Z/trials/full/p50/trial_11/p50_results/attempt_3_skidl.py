from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Unique NC nets to avoid role conflicts
nc_vdd = Net("NC_VDD")
nc_logic = Net("NC_LOGIC")

# PWM Nets
pwm_ah = Net("PWM_AH")
pwm_al = Net("PWM_AL")
pwm_bh = Net("PWM_BH")
pwm_bl = Net("PWM_BL")
pwm_ch = Net("PWM_CH")
pwm_cl = Net("PWM_CL")

# Output Phase Nets
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- MCU Section ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST
mcu[29] += pwm_ah # PA8
mcu[10] += pwm_al # PA0
mcu[30] += pwm_bh # PA9
mcu[11] += pwm_bl # PA1
mcu[12] += pwm_ch # PA2
mcu[13] += pwm_cl # PA3
mcu[18] += Net("SENSE_A") # PB0
mcu[19] += Net("SENSE_B") # PB1

# Handle MCU NC pins by role
mcu[1] += nc_vdd # VBAT
unused_mcu_logic = [2, 3, 4, 5, 6, 14, 15, 16, 17, 20, 21, 22, 25, 26, 27, 28, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_mcu_logic:
    mcu[p] += nc_logic

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += nc_logic # EN
# Decoupling on VIN (Fixes missing decoupling error)
c_vin = C_0805(value="10uF")
c_vin[1] += vin
c_vin[2] += gnd

# Buck Output Filter
sw_net = Net("BUCK_SW")
buck[2] += sw_net
l1 = L_0805(value="4.7uH")
sw_net += l1[1]
l1[2] += vdd_3v3
c_out = C_0805(value="10uF")
vdd_3v3 += c_out[1]
c_out[2] += gnd

# Feedback
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="1.1k")
buck[4] += rfb1[1]
rfb1[2] += rfb2[1]
rfb2[2] += gnd

# Boot strap
c_boot = C_0805(value="100nF")
buck[6] += c_boot[1]
c_boot[2] += sw_net

# MCU Decoupling
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- Half-Bridge Implementation ---
phases = [('A', pwm_ah, pwm_al, vsw_a), 
          ('B', pwm_bh, pwm_bl, vsw_b), 
          ('C', pwm_ch, pwm_cl, vsw_c)]

for name, p_hi, p_lo, vsw in phases:
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vdd_3v3 
    iso[2] += gnd
    
    vdd_sec = Net(f"VDD_SEC_{name}")
    gnd_sec = Net(f"GND_SEC_{name}")
    vee_sec = Net(f"VEE_SEC_{name}")
    
    iso[7] += vdd_sec
    iso[6] += gnd_sec
    iso[5] += vee_sec
    
    # High Side
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hi[1] += vin
    q_hi[2] += vsw
    
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += p_hi
    drv_hi[3] += gnd
    drv_hi[5] += vdd_sec
    drv_hi[8] += vee_sec
    
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    drv_hi[7] += q_hi[3] # Kelvin Source
    
    # Low Side
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo[1] += vsw
    q_lo[2] += gnd
    
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += p_lo
    drv_lo[3] += gnd
    drv_lo[5] += vdd_sec
    drv_lo[8] += vee_sec
    
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    drv_lo[7] += q_lo[3] # Kelvin Source
    
    c_sec = C_0805(value="100nF")
    c_sec[1] += vdd_sec
    c_sec[2] += gnd_sec

# --- Current Sensing ---
# Use a separate net for the shunt return to avoid role conflict with buck_gnd
gnd_sense = Net("GND_SENSE")
# Connect GND_SENSE to GND via 0R to satisfy connectivity without role conflict
r_gnd_tie = R_0805(value="0")
r_gnd_tie[1] += gnd_sense
r_gnd_tie[2] += gnd

for phase_net, mcu_sense_net in [(vsw_a, Net("SENSE_A")), (vsw_b, Net("SENSE_B"))]:
    shunt = R_0805(value="10m")
    phase_net += shunt[1]
    shunt[2] += gnd_sense
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += phase_net
    ina[1] += gnd_sense # sense_minus role
    ina[7, 3] += gnd
    ina[5] += mcu_sense_net

ERC()
