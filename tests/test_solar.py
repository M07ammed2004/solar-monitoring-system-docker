import pytest
from unittest.mock import MagicMock
# هنفترض إن اسم الملف الأساسي بتاعك solar_monitor.py 
# وفيه فانكشن اسمها send_to_redis
from solar_monitor import send_to_redis 

def test_send_to_redis_success():
    # بنعمل Mock لـ Redis client
    mock_redis = MagicMock()
    
    # بيانات تجريبية (الجهد والتيار)
    sample_data = {"voltage": 220, "current": 5}
    
    # بنشغل الفانكشن ونبعت لها الـ Mock
    result = send_to_redis(mock_redis, sample_data)
    
    # التأكد إن الفانكشن نادت على أمر 'set' بتاع Redis مرة واحدة صح
    mock_redis.set.assert_called_once()
    assert result is True

def test_data_validation():
    # اختبار يتأكد إن السيستم بيرفض البيانات الغلط (لو التيار بالسالب مثلاً)
    mock_redis = MagicMock()
    invalid_data = {"voltage": 220, "current": -1}
    
    result = send_to_redis(mock_redis, invalid_data)
    
    assert result is False