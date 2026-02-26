[app]
title = Jarvis
package.name = jarvis
package.domain = org.henthoiba

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO

android.api = 33
android.minapi = 24
android.sdk = 33
android.ndk = 25b

[buildozer]
log_level = 2
