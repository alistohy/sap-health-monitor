import random
from prometheus_client import Counter, Gauge

CPU_USAGE = Gauge(
    "sap_cpu_usage_percent",
    "Simulated SAP host CPU usage percentage",
    ["system_id"],
)

MEMORY_USAGE = Gauge(
    "sap_memory_usage_percent",
    "Simulated SAP host memory usage percentage",
    ["system_id"],
)

WORK_PROCESSES_ACTIVE = Gauge(
    "sap_work_processes_active",
    "Number of active SAP work processes",
    ["system_id", "wp_type"],
)

WORK_PROCESSES_FREE = Gauge(
    "sap_work_processes_free",
    "Number of free SAP work processes",
    ["system_id", "wp_type"],
)

FAILED_JOBS_TOTAL = Counter(
    "sap_failed_jobs_total",
    "Total number of failed SAP background jobs",
    ["system_id"],
)

DIALOG_RESPONSE_TIME = Gauge(
    "sap_dialog_response_time_ms",
    "Simulated SAP average dialog response time in milliseconds",
    ["system_id"],
)

TOTAL_DIALOG_WP = 20
TOTAL_BG_WP = 10


def collect_metrics(system_id: str, spike: bool = False) -> None:
    FAILED_JOBS_TOTAL.labels(system_id=system_id).inc(0)

    if spike:
        cpu = round(random.uniform(88.0, 98.0), 2)
        mem = round(random.uniform(85.0, 96.0), 2)
        active_dia = random.randint(17, TOTAL_DIALOG_WP)
        active_bg = random.randint(8, TOTAL_BG_WP)
        response_ms = round(random.uniform(1200.0, 2500.0), 1)
        FAILED_JOBS_TOTAL.labels(system_id=system_id).inc(random.randint(1, 3))
    else:
        cpu = round(random.uniform(20.0, 55.0), 2)
        mem = round(random.uniform(40.0, 65.0), 2)
        active_dia = random.randint(3, 12)
        active_bg = random.randint(1, 5)
        response_ms = round(random.uniform(150.0, 450.0), 1)
        if random.random() < 0.2:
            FAILED_JOBS_TOTAL.labels(system_id=system_id).inc(1)

    CPU_USAGE.labels(system_id=system_id).set(cpu)
    MEMORY_USAGE.labels(system_id=system_id).set(mem)
    WORK_PROCESSES_ACTIVE.labels(system_id=system_id, wp_type="dialog").set(active_dia)
    WORK_PROCESSES_FREE.labels(system_id=system_id, wp_type="dialog").set(
        TOTAL_DIALOG_WP - active_dia
    )
    WORK_PROCESSES_ACTIVE.labels(system_id=system_id, wp_type="background").set(active_bg)
    WORK_PROCESSES_FREE.labels(system_id=system_id, wp_type="background").set(
        TOTAL_BG_WP - active_bg
    )
    DIALOG_RESPONSE_TIME.labels(system_id=system_id).set(response_ms)
