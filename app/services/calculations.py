import numpy as np

R_AIR = 287.05 #J / kgK
GAMMA_AIR = 1.4 

def hpa_to_pa(p_hpa):
    p = p_hpa * 100
    return p

def celsius_to_kelvin(T_Celsius):
    T_Kelvin = T_Celsius + 273.15
    return T_Kelvin

def calculate_density(pressure_Pa, temperature_K):
    rho = pressure_Pa / (R_AIR * temperature_K)
    return rho

def speed_of_sound(temperature_K):
    a = np.sqrt(GAMMA_AIR * R_AIR * temperature_K)
    return a   

def mach_number(velocity_m_s, speed_of_sound_m_s):
    mach = velocity_m_s / speed_of_sound_m_s
    return mach

def dynamic_pressure(density_kg_m3, velocity_m_s):
    q = (1 / 2) * (density_kg_m3 * velocity_m_s ** 2)
    return q

def rate_of_climb(altitude_m_1, altitude_m_2, time_s_1, time_s_2):
    roc = (altitude_m_2 - altitude_m_1) / (time_s_2 - time_s_1)
    return roc