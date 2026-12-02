
# Diccionario de datos MPPT PHOCOS

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

for direccion, datos in mppt_phocos.items():
    print("Registro:", direccion)
    print("Componente:", datos["hardware_source"])
    print("Limite seguro:", datos["max_safe_value"])
    print("Estado:", datos["system_flag"])
    print("------------------------------")
