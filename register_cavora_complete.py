import requests

TOKEN = "pypi-AgEIcHlwaS5vcmcCJDU1ZWNmMmUwLWE4NGUtNDYyZS1hYzY1LTE3M2QwZTMxNGMyMwACKlszLCJlZjQ3ZDllOS04YmU5LTQ2OWMtYWQ0OC0wODRhZTg4YzZjMTUiXQAABiCt0SR8PPPMEQEHWMSjvTPGfrncRynVuL_a5G8NAfVsmw"

# البيانات الكاملة للتسجيل
data = {
    ':action': 'submit',
    'name': 'cavora',
    'version': '3.0.0',
    'metadata_version': '2.1',
    'author': 'Samir Baladi',
    'author_email': 'gitdeeper@gmail.com',
    'maintainer': 'Samir Baladi',
    'maintainer_email': 'gitdeeper@gmail.com',
    'license': 'CC BY 4.0',
    'platform': 'any',
    'summary': 'CAVORA - Cave Passage Stability and Hydrology Framework',
    'description': 'CAVORA is a field-validated mathematical framework for predicting cave passage stability and hydrological dynamics in karst systems.',
    'keywords': 'cave,karst,hydrology,stability,speleology',
    'home_page': 'https://gitlab.com/gitdeeper4/cavova',
    'download_url': 'https://gitlab.com/gitdeeper4/cavova/-/archive/main/cavova-main.zip',
    'project_urls': 'Homepage,https://cavora.netlify.app,Documentation,https://gitlab.com/gitdeeper4/cavova/-/wikis/home,Source,https://gitlab.com/gitdeeper4/cavova',
    'requires_python': '>=3.8',
    'classifiers': '''Development Status :: 4 - Beta
Intended Audience :: Science/Research
Topic :: Scientific/Engineering :: Hydrology
License :: Other/Proprietary License
Programming Language :: Python :: 3
Programming Language :: Python :: 3.8
Programming Language :: Python :: 3.9
Programming Language :: Python :: 3.10
Operating System :: OS Independent'''
}

print("📤 جاري تسجيل مشروع CAVORA على PyPI...")

response = requests.post(
    'https://upload.pypi.org/legacy/',
    data=data,
    auth=('__token__', TOKEN)
)

print(f"📊 الحالة: {response.status_code}")

if response.status_code == 200:
    print("✅ تم إنشاء مشروع CAVORA على PyPI بنجاح!")
    print("🔗 https://pypi.org/project/cavora/")
elif response.status_code == 400:
    print("❌ خطأ 400: البيانات غير مكتملة أو غير صحيحة")
    print("📝 التفاصيل:", response.text[:500])
else:
    print(f"❌ خطأ: {response.status_code}")
    print("📝 التفاصيل:", response.text[:500])
