import sqlite3
from datetime import datetime

# 数据库文件路径
db_path = 'C:/Users/suyuwen/Desktop/dev/hmi/build/Desktop_Qt_5_15_2_MSVC2019_64bit-Debug/debug/data/db.db'

# ==== 要插入的故障日志数据 ====
faults = [
    {
        'level': 'ERROR',
        'deviceId': 'Camera01',
        'module': 'Video',
        'couplerId': 'CouplerA',
        'faultCode': 'E101',
        'description': 'Camera disconnected'
    },
    {
        'level': 'MEDIUM',
        'deviceId': 'Sensor02',
        'module': 'Temperature',
        'couplerId': 'CouplerB',
        'faultCode': 'E202',
        'description': 'Sensor timeout'
    }
]

# ==== 要插入的操作日志数据 ====
operations = [
    {
        'operatorName': 'Alice',
        'deviceId': 'Camera01',
        'action': 'Restart',
        'target': 'Camera',
        'result': 'SUCCESS',
        'detail': 'Restarted remotely',
        'requestId': 'REQ001',
        'direction': 'UP'
    },
    {
        'operatorName': 'Bob',
        'deviceId': 'Motor03',
        'action': 'Check',
        'target': 'Motor',
        'result': 'FAIL',
        'detail': 'Overheating detected',
        'requestId': 'REQ002',
        'direction': 'DOWN'
    },
    {
        'operatorName': 'CC',
        'deviceId': 'Motor03',
        'action': 'Check',
        'target': 'Motor',
        'result': 'NONE',
        'detail': 'Overheating detected',
        'requestId': 'REQ002',
        'direction': 'DOWN'
    }
]

# 连接数据库
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# ==== 插入故障日志 ====
for f in faults:
    cursor.execute("""
        INSERT INTO fault_log
        (start_time, end_time, level, client_id, module, coupler_id, fault_code, description, status)
        VALUES (datetime('now','localtime'), NULL, ?, ?, ?, ?, ?, ?, 'ACTIVE')
    """, (f['level'], f['deviceId'], f['module'], f['couplerId'], f['faultCode'], f['description']))

# ==== 插入操作日志 ====
for o in operations:
    cursor.execute("""
        INSERT INTO operation_log
        (time, operator_name, client_id, action, target, result, detail, request_id, direction)
        VALUES (datetime('now','localtime'), ?, ?, ?, ?, ?, ?, ?, ?)
    """, (o['operatorName'], o['deviceId'], o['action'], o['target'],
          o['result'], o['detail'], o['requestId'], o['direction']))

# 提交并关闭
conn.commit()
conn.close()

print(f"{len(faults)} 条故障日志和 {len(operations)} 条操作日志已插入。")