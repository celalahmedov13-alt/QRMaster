[app]

title = QR Master
package.name = qrmaster
package.domain = org.qrmaster

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy,qrcode,pillow

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,CAMERA

android.api = 35
android.minapi = 23
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
