import pandas as pd
from time import perf_counter

IN_CSV = "raw_data.csv"
OUT_CSV = "output_latest_by_event.csv"

def run_processor(in_path=IN_CSV, out_path=OUT_CSV):
    df = pd.read_csv(in_path)
    device_col = "device_fk_id"
    df['time_stamp'] = pd.to_datetime(df['time_stamp'], utc=True, errors='coerce')
    df['sts'] = pd.to_datetime(df['sts'], utc=True, errors='coerce')
    df_sorted = df.sort_values('sts').reset_index(drop=True)

    latest = {}
    output_rows = []
    durations = []

    for _, row in df_sorted.iterrows():
        t0 = perf_counter()
        dev = int(row[device_col])
        incoming_ts = row['time_stamp']
        if (dev not in latest) or (pd.isna(latest[dev]['time_stamp']) or incoming_ts >= latest[dev]['time_stamp']):
            latest[dev] = {
                'time_stamp': incoming_ts,
                'latitude': row['latitude'],
                'longitude': row['longitude'],
                'speed': row['speed']
            }
        cur = latest[dev]
        output_rows.append({
            'sts': row['sts'].isoformat(),
            'device_fk_id': dev,
            'latest_time_stamp': cur['time_stamp'].isoformat() if pd.notna(cur['time_stamp']) else None,
            'latitude': cur['latitude'],
            'longitude': cur['longitude'],
            'speed': cur['speed']
        })
        durations.append(perf_counter() - t0)

    out_df = pd.DataFrame(output_rows)
    out_df.to_csv(out_path, index=False)

    total_events = len(df_sorted)
    total_time = sum(durations)
    avg_time_ms = (total_time / total_events) * 1000 if total_events else None
    print(f"Processed {total_events} events.")
    print(f"Average processing time per event (CPU-only): {avg_time_ms:.6f} ms")
    print(f"Output written to: {out_path}")

if __name__ == "__main__":
    run_processor()
