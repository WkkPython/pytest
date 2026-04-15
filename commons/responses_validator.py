# responses_validator.py
def validator(resp, status_code=None, text=None, json=None):
    # 校验状态码
    if status_code is not None:
        assert resp.status_code == status_code

    '''   # 校验响应文本    
   if text is not None:
        assert text in resp.text

    # 校验JSON
    if json is not None:
        assert resp.json() == json
    '''