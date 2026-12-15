from skidl import *

# --- Nets ---
vin = Net("VIN")
vdd_3v3 = Net("3V3")
gnd = Net("GND")
vbus = Net("VBUS_400V")

# Phase Outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[1] += vdd_3v3 

# Mark all unused MCU pins as NC
unused_mcu = [2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# Decoupling for MCU
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- Power Supply (Buck) ---
reg = Part("test", "TPS54302", footprint="test:TPS54302")
reg[3] += vin
reg[1] += gnd
reg[5] += NC

# Fix: Proper Feedback Divider for 3.3V
# FB = 0.6V typically. 3.3V * (R2/(R1+R2)) = 0.6V -> R1=47k, R2=10k (approx)
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += reg[4]
reg[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for Buck VIN
c_vin_reg = C_0805(value="100nF")
c_vin_reg[1] += vin
c_vin_reg[2] += gnd

reg[6] += Net("BOOT_CAP")
c_boot = C_0805(value="100nF")
c_boot[1] += Net("BOOT_CAP")
c_boot[2] += vdd_3v3

sw_node = Net("BUCK_SW")
reg[2] += sw_node
l_out = L_0805(value="4.7uH")
l_out[1] += sw_node
l_out[2] += vdd_3v3
c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# --- PWM Signals ---
pwm_a = Net("PWM_A")
pwm_b = Net("PWM_B")
pwm_c = Net("PWM_C")
mcu[29] += pwm_a
mcu[30] += pwm_b
mcu[31] += pwm_c

# --- Half-Bridge Implementation ---
phases = ['A', 'B', 'C']
pwm_nets = [pwm_a, pwm_b, pwm_c]
vsw_nets = [vsw_a, vsw_b, vsw_c]

for i in range(3):
    phase_id = phases[i]
    pwm_net = pwm_nets[i]
    vsw_net = vsw_nets[i]
    
    # Isolated DC/DC
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vin
    dcdc[2] += gnd
    
    # Decoupling for DC/DC Primary
    c_pri = C_0805(value="100nF")
    c_pri[1] += vin
    c_pri[2] += gnd
    
    vdd_sec = Net(f"VDD_SEC_{phase_id}")
    gnd_sec = Net(f"GND_SEC_{phase_id}")
    vee_sec = Net(f"VEE_SEC_{phase_id}")
    
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # High Side MOSFET and Driver
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hi[1] += vbus
    q_hi[2] += vsw_net
    ks_hi = Net(f"KS_HI_{phase_id}")
    q_hi[3] += ks_hi # Kelvin Source
    
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += pwm_net
    drv_hi[3] += gnd
    drv_hi[5] += vdd_sec
    drv_hi[7] += ks_hi # Driver GND2 -> Kelvin Source
    drv_hi[8] += vee_sec
    
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    # Low Side MOSFET and Driver
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo[1] += vsw_net
    q_lo[2] += gnd_sec
    ks_lo = Net(f"KS_LO_{phase_id}")
    q_lo[3] += ks_lo # Kelvin Source
    
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += pwm_net
    drv_lo[3] += gnd
    drv_lo[5] += vdd_sec
    drv_lo[7] += ks_lo # Driver GND2 -> Kelvin Source
    drv_lo[8] += vee_sec
    
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    # Decoupling for drivers
    c_drv = C_0805(value="100nF")
    c_drv[1] += vdd_sec
    c_drv[2] += gnd_sec

# --- Current Sensing ---
for phase_idx in [0, 1]:
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[7] += gnd
    ina[3] += gnd
    
    p_name = phases[phase_idx]
    # Shunt between MOSFET Source (GND_SEC) and System GND
    shunt = R_0805(value="10")
    shunt[1] += Net(f"GND_SEC_{p_name}")
    shunt[2] += gnd
    
    # Sense across shunt
    ina[8] += shunt[1]
    ina[1] += shunt[2]
    
    mcu[10 if phase_idx==0 else 11] += ina[5]

ERC()
