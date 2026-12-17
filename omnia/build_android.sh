#!/bin/bash
set -euo pipefail
mkdir -p out classes dex
B="$ANDROID_HOME/build-tools/35.0.0"
J="$ANDROID_HOME/platforms/android-35/android.jar"
cat > MainActivity.java <<'JAVA'
package org.omnia.lab;
public class MainActivity extends android.app.Activity {
  public void onCreate(android.os.Bundle state) {
    super.onCreate(state);
    android.widget.TextView view=new android.widget.TextView(this);
    view.setText("OMNIA Android — 42");
    view.setTextSize(28);
    view.setGravity(17);
    setContentView(view);
  }
}
JAVA
cat > AndroidManifest.xml <<'XML'
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="org.omnia.lab" android:versionCode="1" android:versionName="1.0"><uses-sdk android:minSdkVersion="23" android:targetSdkVersion="35"/><application android:label="OMNIA Lab"><activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity></application></manifest>
XML
javac --release 8 -cp "$J" -d classes MainActivity.java
"$B/d8" --lib "$J" --min-api 23 --output dex classes/org/omnia/lab/MainActivity.class
"$B/aapt2" link -I "$J" --manifest AndroidManifest.xml -o unsigned.apk
(cd dex && zip -q ../unsigned.apk classes.dex)
"$B/zipalign" -f 4 unsigned.apk aligned.apk
test -f test.jks || keytool -genkeypair -keystore test.jks -storepass android -keypass android -alias test -dname CN=OMNIA-Test -keyalg RSA -keysize 2048 -validity 30
"$B/apksigner" sign --ks test.jks --ks-pass pass:android --out out/omnia-lab.apk aligned.apk
"$B/apksigner" verify --verbose --print-certs out/omnia-lab.apk | tee out/signature.txt
"$B/zipalign" -c 4 out/omnia-lab.apk
"$B/aapt2" dump badging out/omnia-lab.apk | tee out/manifest.txt
grep -F "package: name='org.omnia.lab'" out/manifest.txt
grep -F "launchable-activity: name='org.omnia.lab.MainActivity'" out/manifest.txt
unzip -t out/omnia-lab.apk
unzip -l out/omnia-lab.apk | grep classes.dex
sha256sum out/omnia-lab.apk > out/sha256.txt
cp MainActivity.java AndroidManifest.xml out/
