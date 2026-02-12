import traceback
modules = ['cv2','numpy','deepface','PIL']
for m in modules:
    try:
        __import__(m)
        print(m + ' OK')
    except Exception:
        print(m + ' ERROR')
        traceback.print_exc()

# Also try importing the app module's detection logic
try:
    import utils.visual_sentiment as vs
    print('\nutils.visual_sentiment file:', vs.__file__)
    print('HAS_DEEPFACE in module:', getattr(vs,'HAS_DEEPFACE', 'MISSING'))
except Exception:
    print('Error importing utils.visual_sentiment')
    traceback.print_exc()
