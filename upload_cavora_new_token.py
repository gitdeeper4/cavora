import requests
import hashlib
import os

# التوكن الجديد الخاص بمشروع cavora
TOKEN = "pypi-AgEIcHlwaS5vcmcCJDdhMGE3MDBiLTQyMDMtNDliNC1iNjkyLTk5MTcxMDgyZmJlOAACKlszLCJlZjQ3ZDllOS04YmU5LTQ2OWMtYWQ0OC0wODRhZTg4YzZjMTUiXQAABiBZkF4qPVm3_cfiwhHvmPMzio8cLuuYAuiRlhO4S0_ckg"

# قراءة الوصف
with open("DESCRIPTION.md", "r", encoding="utf-8") as f:
    description = f.read()

# رفع ملف wheel
wheel_file = "dist/cavora-3.0.0-py2.py3-none-any.whl"
print(f"📤 رفع {wheel_file}...")

with open(wheel_file, 'rb') as f:
    content = f.read()
    md5 = hashlib.md5(content).hexdigest()
    sha256 = hashlib.sha256(content).hexdigest()

data = {
    ':action': 'file_upload',
    'metadata_version': '2.1',
    'name': 'cavora',
    'version': '3.0.0',
    'description': description,
    'filetype': 'bdist_wheel',
    'pyversion': 'py3',
    'md5_digest': md5,
    'sha256_digest': sha256,
    'author': 'Samir Baladi',
    'author_email': 'gitdeeper@gmail.com',
    'license': 'CC BY 4.0',
    'requires_python': '>=3.8',
    'keywords': 'cave,karst,hydrology,stability,speleology',
    'home_page': 'https://gitlab.com/gitdeeper4/cavova',
}

with open(wheel_file, 'rb') as f:
    response = requests.post(
        'https://upload.pypi.org/legacy/',
        files={'content': ('cavora-3.0.0-py2.py3-none-any.whl', f)},
        data=data,
        auth=('__token__', TOKEN),
        timeout=30
    )

print(f"📊 الحالة: {response.status_code}")
if response.status_code == 200:
    print("✅ ✅ ✅ تم رفع wheel بنجاح!")
else:
    print(f"❌ خطأ: {response.text[:200]}")

# رفع ملف المصدر
source_file = "dist/cavora-3.0.0.tar.gz"
print(f"\n📤 رفع {source_file}...")

with open(source_file, 'rb') as f:
    content = f.read()
    md5 = hashlib.md5(content).hexdigest()
    sha256 = hashlib.sha256(content).hexdigest()

data['filetype'] = 'sdist'
data['pyversion'] = 'source'
data['md5_digest'] = md5
data['sha256_digest'] = sha256

with open(source_file, 'rb') as f:
    response = requests.post(
        'https://upload.pypi.org/legacy/',
        files={'content': ('cavora-3.0.0.tar.gz', f)},
        data=data,
        auth=('__token__', TOKEN),
        timeout=30
    )

print(f"📊 الحالة: {response.status_code}")
if response.status_code == 200:
    print("✅ ✅ ✅ تم رفع المصدر بنجاح!")
else:
    print(f"❌ خطأ: {response.text[:200]}")

print("\n🎉 انتهى!")
print("🔗 https://pypi.org/project/cavora/3.0.0/")
