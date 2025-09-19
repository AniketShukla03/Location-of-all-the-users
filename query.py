import sys
import pandas as pd

OUT_CSV = "output_latest_by_event.csv"

def query_latest_at_time(device_id, query_time_str):
    df = pd.read_csv(OUT_CSV)
    df['sts'] = pd.to_datetime(df['sts'], utc=True, errors='coerce')
    df = df[df['device_fk_id'] == int(device_id)]
    qtime = pd.to_datetime(query_time_str, utc=True)
    df = df[df['sts'] <= qtime]
    if df.empty:
        print("NO_DATA")
        return
    last = df.sort_values('sts').iloc[-1]
    print({
        'sts': last['sts'].isoformat(),
        'device_fk_id': int(last['device_fk_id']),
        'latest_time_stamp': last['latest_time_stamp'],
        'latitude': float(last['latitude']),
        'longitude': float(last['longitude']),
        'speed': int(last['speed'])
    })

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python query.py <device_id> <ISO-query-time>")
        sys.exit(1)
    device_id = sys.argv[1]
    qtime = sys.argv[2]
    query_latest_at_time(device_id, qtime)
