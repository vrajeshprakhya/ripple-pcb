from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Phase Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Logic Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# FIX: Missing decoupling on buck_vin
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# FIX: Use unique nets for NC pins to avoid role conflicts
u_buck[5] += Net("NC_BUCK_EN") 
u_buck[6] += Net("NC_BUCK_BOOT")

# Buck output stage
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_buck = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_logic
c_buck[1] += vdd_logic
c_buck[2] += gnd_pri

# Feedback divider
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# --- Half-Bridge Implementation Function ---
def half_bridge(phase_idx, pwm_h, pwm_l, vsw_net):
    # Isolated Power for this bridge
    gnd_sec = Net(f"GND_SEC_{phase_idx}")
    vdd_sec = Net(f"VDD_SEC_{phase_idx}")
    vee_sec = Net(f"VEE_SEC_{phase_idx}")
    
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_logic
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Decoupling for isolated supply
    c_sec = C_0805(value="1uF")
    c_sec[1] += vdd_sec
    c_sec[2] += gnd_sec
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic # EN high
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[3] += gnd_sec # COM
    
    # FIX: Unique NC nets for driver pins
    drv[1] += Net(f"NC_DRV{phase_idx}_1")
    drv[2] += Net(f"NC_DRV{phase_idx}_2")
    drv[7] += Net(f"NC_DRV{phase_idx}_7")
    drv[12] += Net(f"NC_DRV{phase_idx}_12")
    drv[13] += Net(f"NC_DRV{phase_idx}_13")
    drv[16] += Net(f"NC_DRV{phase_idx}_16")
    
    # Decoupling for Driver VCC
    c_vcc = C_0805(value="100nF")
    c_vcc[1] += vdd_logic
    c_vcc[2] += gnd_pri

    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_h[2] += vin
    q_h[3] += vsw_net
    q_l[2] += vsw_net
    q_l[3] += gnd_sec 
    
    # Gate Drive Networks (Separate Turn-on/off)
    def gate_network(drv_pin, q_gate):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_on = D_BAT165()
        d_off = D_BAT165()
        
        net_drv = Net()
        drv_pin += net_drv
        
        # Turn-on path: drv -> r_on -> gate
        net_drv += r_on[1]
        r_on[2] += q_gate
        
        # Turn-off path: drv -> d_on -> r_off -> gate
        net_drv += d_on[1] 
        d_on[2] += r_off[1]
        r_off[2] += q_gate
        
        # Anti-parallel for the other direction
        d_off[1] += q_gate
        d_off[2] += net_drv

    gate_network(drv[4], q_h[1]) # OUTH
    gate_network(drv[6], q_l[1]) # OUTL

# Instantiate 3 phases
half_bridge(1, pwm_1h, pwm_1l, vsw_1)
half_bridge(2, pwm_2h, pwm_2l, vsw_2)
half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
