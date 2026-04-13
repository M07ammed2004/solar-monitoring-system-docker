import redis
import os

def send_to_redis(redis_client, data):
    """
    فانكشن بتبعت بيانات الطاقة لـ Redis.
    redis_client: ده اللي بنحقنه سواء حقيقي أو Mock.
    data: قاموس فيه القراءات (الجهد والتيار).
    """
    try:
        # تأكد إن البيانات منطقية (مثلاً تيار مش بالسالب)
        if data.get('current', 0) < 0 or data.get('voltage', 0) < 0:
            print("خطأ: قراءات سالبة غير منطقية!")
            return False
        
        # بنخزن البيانات في Redis (مثلاً بصيغة Key-Value)
        # استخدمنا f-string عشان نخلي الـ Key فيه Voltage للتوضيح
        redis_client.set("solar_status", str(data))
        return True
    except Exception as e:
        print(f"فشل الاتصال بـ Redis: {e}")
        return False

if __name__ == "__main__":
    # الجزء ده بيشتغل بس لما تشغل الملف ده مباشرة مش وقت الـ Test
    # بنعرف الـ Client الحقيقي هنا
    r_client = redis.Redis(host='localhost', port=6379, db=0)
    
    # قراءة تجريبية
    my_data = {"voltage": 225, "current": 4.8}
    
    if send_to_redis(r_client, my_data):
        print("تم إرسال البيانات بنجاح! ✅")
    else:
        print("فشل الإرسال! ❌")