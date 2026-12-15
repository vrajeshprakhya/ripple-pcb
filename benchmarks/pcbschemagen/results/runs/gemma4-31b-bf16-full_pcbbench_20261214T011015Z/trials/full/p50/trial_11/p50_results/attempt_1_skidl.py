from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# PWM Nets from MCU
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

# --- MCU Section ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd # BOOT0 low
mcu[7] += vdd_3v3 # NRST pull-up (simplified)

# PWM Outputs
mcu[29] += pwm_ah # PA8
mcu[10] += pwm_al # PA0
mcu[30] += pwm_bh # PA9
mcu[11] += pwm_bl # PA1
mcu[12] += pwm_ch # PA2
mcu[13] += pwm_cl # PA3

# --- Power Supply (Buck) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd
buck[5] += NC
# Feedback loop simplified: Vout = 3.3V
rfb = R_0805(value="10k")
buck[4] += rfb[1]
rfb[2] += vdd_3v3 # Simplified FB for example

# MCU Decoupling
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd

# --- Half-Bridge Implementation ---
phases = [('A', pwm_ah, pwm_al, vsw_a), 
          ('B', pwm_bh, pwm_bl, vsw_b), 
          ('C', pwm_ch, pwm_cl, vsw_c)]

for name, p_hi, p_lo, vsw in phases:
    # Isolated Power for this phase
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso[1] += vdd_3v3 # Primary input from buck
    iso[2] += gnd
    
    # Secondary Rails
    vdd_sec = Net(f"VDD_SEC_{name}")
    gnd_sec = Net(f"GND_SEC_{name}")
    vee_sec = Net(f"VEE_SEC_{name}")
    
    iso[7] += vdd_sec
    iso[6] += gnd_sec
    iso[5] += vee_sec
    
    # High Side MOSFET and Driver
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hi[1] += vin
    q_hi[2] += vsw
    
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += p_hi
    drv_hi[3] += gnd
    drv_hi[5] += vdd_sec
    drv_hi[7] += gnd_sec # This is a simplification; usually HS has its own floating GND
    drv_hi[8] += vee_sec
    
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    drv_hi[7] += q_hi[3] # Kelvin Source
    
    # Low Side MOSFET and Driver
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo[1] += vsw
    q_lo[2] += gnd
    
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += p_lo
    drv_lo[3] += gnd
    drv_lo[5] += vdd_sec
    drv_lo[7] += gnd_sec
    drv_lo[8] += vee_sec
    
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    drv_lo[7] += q_lo[3] # Kelvin Source
    
    # Decoupling for drivers
    c_drv = C_0805(value="100nF")
    c_drv[1] += vdd_sec
    c_drv[2] += gnd_sec

# --- Current Sensing ---
# Sense Phase A and B
for phase_net, mcu_pin in [(vsw_a, 18), (vsw_b, 19)]:
    shunt = R_0805(value="10m")
    phase_net += shunt[1]
    shunt_low = Net()
    shunt[2] += shunt_low
    shunt_low += gnd
    
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_3v3
    ina[2, 4] += gnd
    ina[8] += phase_net
    ina[1] += shunt_low
    ina[7, 3] += gnd
    ina[5] += mcu[mcu_pin]

ERC()
