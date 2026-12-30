---
name: penka-native-export
description: "Generate a React Native screen and StyleSheet. خروجی اپ موبایل"
---
# Generate a React Native screen and StyleSheet

Review Native.tsx inside an existing React Native project. Wrap the screen with host safe areas and navigation, retain native Pressable behavior and dynamic font sizing. Check talkback, long RTL text, keyboard and rotation on target devices. Browser preview is not a native build.

Use the original project framework and trusted inputs. Follow [local input and output rules](../penka-local-design/scripts/README.md). From this guide directory, with a reviewed project brief and an unused output path:

```sh
python3 ../penka-local-design/scripts/studio.py react-native brief.json out-react-native
```

If Python is absent, apply the steps manually using existing tools. Keep files local. Do not send project data to another service. Report generated files separately from runtime checks and list skipped checks.
