import requests

TOKEN = "pypi-AgEIcHlwaS5vcmcCJDU1ZWNmMmUwLWE4NGUtNDYyZS1hYzY1LTE3M2QwZTMxNGMyMwACKlszLCJlZjQ3ZDllOS04YmU5LTQ2OWMtYWQ0OC0wODRhZTg4YzZjMTUiXQAABiCt0SR8PPPMEQEHWMSjvTPGfrncRynVuL_a5G8NAfVsmw"

# تسجيل المشروع (إنشاء القالب)
data = {
    ':action': 'submit',
    'name': 'cavora',
    'version': '3.0.0',
    'metadata_version': '2.1',
    'description': 'CAVORA - Cave Passage Stability and Hydrology Framework',
    'author': 'Samir Baladi',
    'author_email': 'gitdeeper@gmail.com',
    'license': 'CC BY 4.0',
    'platform': 'any',
    'classifiers': [
        'Development Status :: 4 - Beta',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering :: Hydrology',
        'License :: Other/Proprietary License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ]
}

response = requests.post(
    'https://upload.pypi.org/legacy/',
    data=data,
    auth=('__token__', TOKEN)
)

print(f"📊 الحالة: {response.status_code}")
if response.status_code == 200:
    print("✅ تم إنشاء مشروع CAVORA على PyPI!")
else:
    print(f"❌ خطأ: {response.text[:200]}")
