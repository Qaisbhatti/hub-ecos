import json
import time
import requests



def power():

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'dfizDZASlO7_KB8HI-cwPCclrnqtXZrmQ2xcIG9hlOlVFAoLGzxvFeqoJf6XTpYf',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Language': 'en_US',
        'Origin': 'https://hub.ecos.weiheng-tech.com',
        'Referer': 'https://hub.ecos.weiheng-tech.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
        'client': 'browser',
        'roleId': '11',
        'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
        'deviceName': 'SHA50202020238G039',
    }

    response = requests.post('https://api-ecos-au.weiheng-tech.com/api/service/device/info/power', headers=headers, json=json_data)

    print("power : ", response)

    response_data = json.loads(response.text)

    solor = response_data['data']['solarPower']

    grid = response_data['data']['meterPower']

    home = response_data['data']['homePower']

    eps = response_data['data']['epsPower']

    battery = response_data['data']['batteryPower']

    data_payload = {
        "Solar": solor,
        "Grid": grid,
        "Home": home,
        "EPS": eps,
        "Battery": battery
    }


    power_data_list.append(data_payload)

    with open("hub_ecos_power.json", 'w', encoding='utf-8') as j:
        json.dump(power_data_list, j, indent=4, ensure_ascii=False)


def inverter():

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'dfizDZASlO7_KB8HI-cwPCclrnqtXZrmQ2xcIG9hlOlVFAoLGzxvFeqoJf6XTpYf',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Language': 'en_US',
        'Origin': 'https://hub.ecos.weiheng-tech.com',
        'Referer': 'https://hub.ecos.weiheng-tech.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
        'client': 'browser',
        'roleId': '11',
        'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
        'deviceName': 'SHA50202020238G039',
    }

    response = requests.post(
        'https://api-ecos-au.weiheng-tech.com/api/service/single-phase/device/info/inverter',
        headers=headers,
        json=json_data,
    )

    print("inverter : ",response)

    response_data = json.loads(response.text)

    mode = response_data['data']['runData']['runMode']

    wait_time = response_data['data']['runData']['waitTime']

    e1 = response_data['data']['runData']['error1']

    e2 = response_data['data']['runData']['error2']

    e3 = response_data['data']['runData']['error3']

    inv_heat_sink = response_data['data']['runData']['inverterSinkTemp']

    buckboost = response_data['data']['runData']['batterySinkTemp']

    air = response_data['data']['runData']['airTemp']

    capacitor = response_data['data']['runData']['capTemp']

    inv_code = response_data['data']['runData']['inverterErrorCode']

    bat_code = response_data['data']['runData']['batteryErrorCode']

    arm_code = response_data['data']['runData']['armErrorCode']

    run_data_dict = {
        "Mode": mode,
        "Wait Time": wait_time,
        "E1": e1,
        "E2": e2,
        "E3": e3,
        "Inv Heat Sink": inv_heat_sink,
        "BuckBoost": buckboost,
        "Air": air,
        "Capacitor": capacitor,
        "Inv Code": inv_code,
        "Bat Code": bat_code,
        "ARM Code": arm_code
    }

    v_bus = response_data['data']['dcData']['dcvBus']

    v_pv1 = response_data['data']['dcData']['dcvPv1']

    i_pv1 = response_data['data']['dcData']['dciPv1']

    p_pv1 = response_data['data']['dcData']['dcpPv1']

    v_pv2 = response_data['data']['dcData']['dcvPv2']

    i_pv2 = response_data['data']['dcData']['dciPv2']

    p_pv2 = response_data['data']['dcData']['dcpPv2']

    dc_data_dict = {
        "V Bus": v_bus,
        "V PV1": v_pv1,
        "I PV1": i_pv1,
        "P PV1": p_pv1,
        "V PV2": v_pv2,
        "I PV2": i_pv2,
        "P PV2": p_pv2
    }

    v_r = response_data['data']['acData']['acVacR']

    i_r = response_data['data']['acData']['acIacR']

    f_r = response_data['data']['acData']['acFreqR']

    p_r = response_data['data']['acData']['acPacR']

    p = response_data['data']['acData']['power']

    q = response_data['data']['acData']['reactivePower']

    pf = response_data['data']['acData']['pf']

    ac_data_dict = {
        "V(R)": v_r,
        "I(R)": i_r,
        "f(R)": f_r,
        "P(R)": p_r,
        "P": p,
        "Q": q,
        "PF": pf
    }

    data_payload = {
        "Run Data": run_data_dict,
        "DC Data": dc_data_dict,
        "AC Data": ac_data_dict
    }

    inverter_data_list.append(data_payload)

    with open("hub_ecos_inverter.json", 'w', encoding='utf-8') as j:
        json.dump(inverter_data_list, j, indent=4, ensure_ascii=False)


def meter():

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'dfizDZASlO7_KB8HI-cwPCclrnqtXZrmQ2xcIG9hlOlVFAoLGzxvFeqoJf6XTpYf',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Language': 'en_US',
        'Origin': 'https://hub.ecos.weiheng-tech.com',
        'Referer': 'https://hub.ecos.weiheng-tech.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
        'client': 'browser',
        'roleId': '11',
        'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
        'deviceName': 'SHA50202020238G039',
    }

    response = requests.post(
        'https://api-ecos-au.weiheng-tech.com/api/service/single-phase/device/info/meter',
        headers=headers,
        json=json_data,
    )

    print(response)
    response_data = json.loads(response.text)

    v_r = response_data['data']['vacR']

    f_r = response_data['data']['freqR']

    q = response_data['data']['reactivePower']

    data_payload = {
        "V(R)": v_r,
        "f(R)": f_r,
        "Q": q
    }

    meter_data_list.append(data_payload)

    with open("hub_ecos_meter.json", 'w', encoding='utf-8') as j:
        json.dump(meter_data_list, j, indent=4)


def esp():

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'dfizDZASlO7_KB8HI-cwPCclrnqtXZrmQ2xcIG9hlOlVFAoLGzxvFeqoJf6XTpYf',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Language': 'en_US',
        'Origin': 'https://hub.ecos.weiheng-tech.com',
        'Referer': 'https://hub.ecos.weiheng-tech.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
        'client': 'browser',
        'roleId': '11',
        'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
        'deviceName': 'SHA50202020238G039',
    }

    response = requests.post(
        'https://api-ecos-au.weiheng-tech.com/api/service/single-phase/device/info/esp',
        headers=headers,
        json=json_data,
    )

    print("esp", response)
    response_data = json.loads(response.text)


    voltage_r = response_data['data']['voltageR']

    freq_r = response_data['data']['freqR']

    p_r = response_data['data']['pr']

    current_r = response_data['data']['currentR']

    q_r = response_data['data']['qr']

    data_payload = {
        "Voltage(R)": voltage_r,
        "Freq(R)": freq_r,
        "P(R)": p_r,
        "Current(R)": current_r,
        "Q(R)": q_r
    }

    esp_data_list.append(data_payload)


    with open("hub_ecos_esp.json", 'w', encoding='utf-8') as j:
        json.dump(esp_data_list, j, indent=4)


def battery_info():

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'dfizDZASlO7_KB8HI-cwPCclrnqtXZrmQ2xcIG9hlOlVFAoLGzxvFeqoJf6XTpYf',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Language': 'en_US',
        'Origin': 'https://hub.ecos.weiheng-tech.com',
        'Referer': 'https://hub.ecos.weiheng-tech.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
        'client': 'browser',
        'roleId': '11',
        'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    json_data = {
        'deviceName': 'SHA50202020238G039',
        'batteryIdx': 0,
    }

    response = requests.post(
        'https://api-ecos-au.weiheng-tech.com/api/service/single-phase/device/info/battery',
        headers=headers,
        json=json_data,
    )

    print(response)

    response_data = json.loads(response.text)
    # with open("hub.ecos0.json", 'w', encoding='utf-8') as j:
    #     json.dump(response_data, j, indent=4, ensure_ascii=False)

    battery_serial = response_data['data']['batSerialNumber']

    voltage_dsp = response_data['data']['voltageDsp']

    voltage_bms = response_data['data']['voltageBms']

    min_discharge_voltage = response_data['data']['minVoltageDischarge']

    max_charge_voltage = response_data['data']['maxVoltageCharge']

    soc = response_data['data']['soc']

    bms_last_charge_capacity = response_data['data']['bmsLaterChgCapacity']

    powerdsp = response_data['data']['powerDsp']

    errorh32 = response_data['data']['errorH32']

    battery_fault = response_data['data']['faultH16']

    temperature = response_data['data']['temperature']

    remaining_capacity = response_data['data']['remainCapacity']

    max_cell_voltage = response_data['data']['cellMaxVoltage']

    min_cell_voltage = response_data['data']['cellMinVoltage']

    max_cell_temperature = response_data['data']['cellMaxTemp']

    min_cell_temperature = response_data['data']['cellMinTemp']

    battery_charge_energy = response_data['data']['bateTotalCharge']

    current_dsp = response_data['data']['currentDsp']

    current_bms = response_data['data']['currentBms']

    max_charge_current = response_data['data']['maxCurrentCharge']

    max_discharge_current = response_data['data']['maxCurrentDischarge']

    soh = response_data['data']['soh']

    bms_last_discharge_capacity = response_data['data']['bmsLaterDischgCapacity']

    Power_bms = response_data['data']['powerBms']

    basic_state = response_data['data']['basicStatus']

    battery_alarm = response_data['data']['alarmL16']

    cycle_times = response_data['data']['cycleTimes']

    switch_status = response_data['data']['switchStatus']

    max_cell_voltage_id = response_data['data']['cellMaxVoltageId']

    min_cell_voltage_id = response_data['data']['cellMinVoltageId']

    max_cell_temperature_id = response_data['data']['cellMaxTempId']

    min_cell_temperature_id = response_data['data']['cellMinTempId']

    battery_discharge_energy = response_data['data']['bateTotalDischarge']


    data_payload = {
        "Battery Serial": battery_serial,
        "Voltage DSP": voltage_dsp,
        "Voltage BMS":voltage_bms,
        "Min Discharge Voltage": min_discharge_voltage,
        "Max Charge Voltage": max_charge_voltage,
        "SOC": soc,
        "BMS Last Charge Capacity": bms_last_charge_capacity,
        "Power DSP": powerdsp,
        "Error H32": errorh32,
        "Battery Fault": battery_fault,
        "Temperature": temperature,
        "Remaining Capacity": remaining_capacity,
        "Max Cell Voltage": max_cell_voltage,
        "Min Cell Voltage": min_cell_voltage,
        "Max Cell Temperature": max_cell_temperature,
        "Min Cell Temperature": min_cell_temperature,
        "Battery Charge Energy": battery_charge_energy,
        "Current DSP": current_dsp,
        "Current BMS": current_bms,
        "Max Charge Current": max_charge_current,
        "Max Discharge Current": max_discharge_current,
        "SOH": soh,
        "BMS Last Discharge Capacity": bms_last_discharge_capacity,
        "Power BMS": Power_bms,
        "Basic State": basic_state,
        "Battery Alarm": battery_alarm,
        "Cycle Times": cycle_times,
        "Switch Status": switch_status,
        "Max Cell Voltage ID": max_cell_voltage_id,
        "Min Cell Voltage ID": min_cell_voltage_id,
        "Max Cell Temperature ID": max_cell_temperature_id,
        "Min Cell Temperature ID": min_cell_temperature_id,
        "Battery Discharge Energy": battery_discharge_energy
    }

    battery_data_list.append(data_payload)

    with open("hub_ecos_battery.json", 'w', encoding='utf-8') as j:
        json.dump(battery_data_list, j, indent=4, ensure_ascii=False)



if __name__ == "__main__":

    power_data_list = []
    inverter_data_list = []
    meter_data_list = []
    esp_data_list = []
    battery_data_list = []

    while True:
        power()
        inverter()
        meter()
        esp()
        battery_info()
        time.sleep(60)