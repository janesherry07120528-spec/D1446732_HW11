# HW11 第二題｜再行銷邀請名單：預算不夠時，還要繼續看嗎？
# 姓名：江家禎  學號：D1446732

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

# --- 測試一 ---
MAX_SENDS = 3
print("\n學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif person["cost"] > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", len(candidates) - checked)

# --- 測試二 ---
MAX_SENDS = 4
print("\n學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif person["cost"] > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", len(candidates) - checked)
