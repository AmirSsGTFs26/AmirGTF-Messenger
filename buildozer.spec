[app]
title = GTF Binary Converter
package.name = gtfbinaryconverter
package.domain = org.gtf
source.dir = .
source.include_exts = py,kv,png,jpg,txt,atlas
version = 1.0.0
requirements = python3,kivy==2.3.1,pillow,openssl,android,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,READ_MEDIA_IMAGES,READ_MEDIA_VIDEO
android.api = 33
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.build_tools_version = 33.0.2
android.skip_update = False

[buildozer]
log_level = 2
warn_on_root = 0
