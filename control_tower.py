import numpy as np
class ControlTower:
    def __init__(s): s.alerts=[]; s.metrics={}
    def monitor(s,data):
        for item in data:
            checks=[]
            if item.get("inv_days",99)<item.get("min_days",7): checks.append(("LOW_INVENTORY","critical"))
            if item.get("on_time_pct",100)<item.get("target_otd",95): checks.append(("OTD_MISS","warning"))
            if item.get("quality_ppm",0)>item.get("max_ppm",500): checks.append(("QUALITY_ALERT","critical"))
            if item.get("lead_time_actual",0)>item.get("lead_time_planned",0)*1.3: checks.append(("LT_DEVIATION","warning"))
            if item.get("cost_actual",0)>item.get("cost_budget",0)*1.1: checks.append(("COST_OVERRUN","warning"))
            for alert_type,severity in checks:
                s.alerts.append({"entity":item["name"],"type":alert_type,"severity":severity,"value":item.get(alert_type.lower().split("_")[0]+"_actual",0)})
        return s.alerts
    def summary(s):
        critical=sum(1 for a in s.alerts if a["severity"]=="critical")
        warning=sum(1 for a in s.alerts if a["severity"]=="warning")
        by_type={}
        for a in s.alerts: by_type[a["type"]]=by_type.get(a["type"],0)+1
        return {"total_alerts":len(s.alerts),"critical":critical,"warning":warning,"by_type":by_type}
if __name__=="__main__":
    ct=ControlTower()
    data=[{"name":"Supplier-A","inv_days":3,"min_days":7,"on_time_pct":92,"target_otd":95,"quality_ppm":600,"max_ppm":500},
          {"name":"DC-East","inv_days":12,"min_days":7,"lead_time_actual":18,"lead_time_planned":10,"cost_actual":55000,"cost_budget":50000}]
    ct.monitor(data); print(ct.summary())
    for a in ct.alerts: print(a)
