import re

def validar_curp(curp):
    return bool(re.match(r'^[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d$', curp))

def validar_rfc(rfc):
    return bool(re.match(r'^[A-Z]{3,4}\d{6}[A-Z0-9]{3}$', rfc))