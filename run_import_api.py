import traceback
try:
    import api.api as appmod
    print('Imported api.api successfully')
except Exception:
    traceback.print_exc()
    raise
