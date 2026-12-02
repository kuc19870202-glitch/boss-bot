import time
import requests
from datetime import datetime, timedelta, timezone

# ★ [필수] 디스코드 채널 웹훅 URL을 여기에 입력하세요!
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1577634537880428654/_YuM31jcSfwo9-laEBSK7maG1kemipihfGw8YQFnDpfGzPQAVFPsgWwku0B3YqJBEWKt"

# 한국 표준시(KST, UTC+9) 설정
KST = timezone(timedelta(hours=9))

def send_discord_webhook(message):
    """디스코드 웹훅으로 메시지를 전송하며, tts=True를 통해 음성으로 읽어줍니다."""
    if not DISCORD_WEBHOOK_URL or "여기에" in DISCORD_WEBHOOK_URL:
        print(f"[웹훅 미설정] {message}")
        return
    try:
        # "tts": True 옵션 추가 (디스코드 채널에서 음성으로 읽어줌)
        payload = {
            "content": message,
            "tts": True
        }
        requests.post(DISCORD_WEBHOOK_URL, json=payload, timeout=5)
    except Exception as e:
        print(f"웹훅 전송 에러: {e}")

# 보스 데이터베이스 (따옴표와 파이썬 딕셔너리 문법이 완벽히 적용됨)
BOSS_DATA = [
    { "id": 1, "name": "바포메트", "days": [0,1,2,3,4,5,6], "times": ["08:00", "20:00"] },
    { "id": 2, "name": "데스나이트", "days": [1,3,6], "times": ["04:00", "13:00", "21:00"] },
    { "id": 3, "name": "데몬", "days": [2,3,6,0], "times": ["03:00", "14:00", "22:00"] },
    { "id": 4, "name": "커츠(본토)", "days": [1,3,5], "times": ["10:00", "22:00"] },
    { "id": 5, "name": "피닉스", "days": [1,5,0], "times": ["15:00", "23:00"] },
    { "id": 6, "name": "거대 여왕개미", "days": [2,4,0], "times": ["12:00", "20:00"] },
    { "id": 7, "name": "카스파", "days": [0,1,2,3,4,5,6], "times": ["01:20", "05:00", "09:00", "13:00", "17:00", "21:00"] },
    { "id": 8, "name": "네크로맨서", "days": [0,1,2,3,4,5,6], "times": ["02:00", "06:00", "10:00", "14:00", "18:00", "22:00"] },
    { "id": 9, "name": "베레스", "days": [0,1,2,3,4,5,6], "times": ["04:00", "16:00"] },
    { "id": 10, "name": "거인 모닝스타", "days": [2,4], "times": ["09:00", "19:00"] },
    { "id": 11, "name": "흑장로", "days": [0,1,2,3,4,5,6], "times": ["03:00", "11:00", "19:00"] },
    { "id": 12, "name": "얼음 여왕", "days": [1,5], "times": ["13:00", "22:00"] },
    { "id": 13, "name": "왜곡의 제니스 퀸", "days": [2,4,6,0], "times": ["11:00", "19:00"] },
    { "id": 14, "name": "불신의 시어", "days": [1,3,5,6,0], "times": ["08:00", "16:00"] },
    { "id": 15, "name": "공포의 뱀파이어", "days": [2,4,6,0], "times": ["15:00", "23:00"] },
    { "id": 16, "name": "죽음의 좀비 로드", "days": [1,3,5,0], "times": ["14:00", "21:00"] },
    { "id": 17, "name": "테베 아누비스", "days": [2,4,6,0], "times": ["18:00", "23:00"] },
    { "id": 18, "name": "커츠(말섬)", "days": [2,4,6,0], "times": ["10:00", "22:00"] },
    { "id": 19, "name": "지옥의 쿠거", "days": [2,4,6,0], "times": ["13:00", "21:00"] },
    { "id": 20, "name": "불사의 좀비 머미 로드", "days": [1,3,5,0], "times": ["08:00", "18:00"] },
    { "id": 21, "name": "(월드) 코카트리스 킹", "days": [0,1,2,3,4,5,6], "times": ["19:30"] },
    { "id": 22, "name": "아이리스", "days": [2,4,6,0], "times": ["12:00", "20:00"] },
    { "id": 23, "name": "나이트발드", "days": [1,3,5,0], "times": ["11:00", "20:00"] },
    { "id": 24, "name": "타락", "days": [2,4,6,0], "times": ["10:00", "19:00"] },
    { "id": 25, "name": "발록", "days": [1,3,6,0], "times": ["13:00", "21:00"] },
    { "id": 26, "name": "불명의 리치", "days": [2,4,6], "times": ["10:00", "23:00"] },
    { "id": 27, "name": "오만한 우그누스", "days": [1,3,5,0], "times": ["17:00", "00:00"] },
    { "id": 30, "name": "사신 그림 리퍼", "days": [1,3,5,6], "times": ["12:00", "22:00"] }
]

alerted_keys = set()

def get_next_spawn(boss, now):
    best_date = None
    best_time_str = ''
    
    for d_offset in range(8):
        check_date = datetime(now.year, now.month, now.day) + timedelta(days=d_offset)
        day_of_week = check_date.weekday() # 월(0)~일(6)
        js_day_of_week = (day_of_week + 1) % 7

        for t_str in boss["times"]:
            hh, mm = map(int, t_str.split(':'))
            target_date = check_date.replace(hour=hh, minute=mm, second=0, microsecond=0)
            
            base_day = js_day_of_week
            if hh == 0 and mm == 0:
                target_date += timedelta(days=1)
                prev_date = check_date
                base_day = (prev_date.weekday() + 1) % 7

            # 우그누스 화요일(2) 예외 처리
            if boss["id"] == 27 and target_date.weekday() == 1: 
                continue

            if base_day not in boss["days"]:
                continue

            if target_date > now and (best_date is None or target_date < best_date):
                best_date = target_date
                best_time_str = t_str
                
    return best_date, best_time_str

def main():
    print("보스 알림 봇이 시작되었습니다")
    send_discord_webhook("보스 알림 봇이 켜졌습니다")

    while True:
        # 한국 시간(KST)을 기준으로 현재 시간 산출
        now = datetime.now(KST).replace(tzinfo=None)
        
        for boss in BOSS_DATA:
            next_date, time_str = get_next_spawn(boss, now)
            if not next_date:
                continue
                
            diff_sec = int((next_date - now).total_seconds())
            
            key_5m = f"{boss['id']}_{int(next_date.timestamp())}_5m"
            key_0m = f"{boss['id']}_{int(next_date.timestamp())}_0m"
            
            # 5분 전 (300초) 알림
            if diff_sec == 300 and key_5m not in alerted_keys:
                alerted_keys.add(key_5m)
                msg = f"[{boss['name']}]출현 5분 전 입니다! ({time_str})"
                send_discord_webhook(msg)
                
            # 정각 (1초 이내) 알림
            elif 0 <= diff_sec <= 2 and key_0m not in alerted_keys:
                alerted_keys.add(key_0m)
                msg = f"[{boss['name']}]보스가 출현 했습니다"
                send_discord_webhook(msg)

        # 1초마다 시간 체크
        time.sleep(1)

if __name__ == '__main__':
    main()

if __name__ == '__main__':
    main()
