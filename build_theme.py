#!/usr/bin/env python3
import os
import zipfile
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESOURCES_DIR = os.path.join(BASE_DIR, "src", "main", "resources")
DIST_DIR = os.path.join(BASE_DIR, "dist")
VERSION = "1.0.1"
PLUGIN_NAME = f"homura-theme-{VERSION}"

def build():
    os.makedirs(DIST_DIR, exist_ok=True)
    jar_path = os.path.join(DIST_DIR, f"{PLUGIN_NAME}.jar")
    zip_path = os.path.join(DIST_DIR, f"{PLUGIN_NAME}.zip")

    # 1. Create the plugin JAR file
    print(f"Building JAR: {jar_path}")
    with zipfile.ZipFile(jar_path, 'w', zipfile.ZIP_DEFLATED) as jar:
        for root, dirs, files in os.walk(RESOURCES_DIR):
            for file in files:
                abs_file = os.path.join(root, file)
                rel_file = os.path.relpath(abs_file, RESOURCES_DIR)
                arcname = rel_file.replace(os.path.sep, '/')
                jar.write(abs_file, arcname)
                print(f"  + {arcname}")

    # 2. Create the standard JetBrains Plugin ZIP distribution (homura-theme/lib/*.jar)
    print(f"Building ZIP distribution: {zip_path}")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zip_dist:
        zip_dist.write(jar_path, f"homura-theme/lib/{PLUGIN_NAME}.jar")
        print(f"  + homura-theme/lib/{PLUGIN_NAME}.jar")

    print("\n✅ Build succeeded!")
    print(f"📦 Plugin JAR: {jar_path}")
    print(f"📦 Plugin ZIP: {zip_path}")

if __name__ == "__main__":
    build()
