# Edge Password Recovery Tool

**Please use this for educational purposes only.**

## Compatibility
- Works with **v10 encryption format** (Microsoft Edge Chromium and other Chromium-based browsers)
- **Tested on**: Microsoft Edge Version 144.0.3719.115 (Official build) (64-bit)
- Updates for newer formats (v20+) will be available as solutions are discovered

## Background
This tool was created for users who lost access to their saved passwords after restoring their PC to an older state without proper backups. It recovers passwords from a backed-up Edge `User Data` folder from `C:\Users\[USERNAME]\AppData\Local\Microsoft\Edge`.

## ⚠️ Requirements & Limitations

### **MUST match original system:**
- Same Windows user account (same SID)
- Same user password
- Same machine (not recommended for different machines)

### **AVOID these scenarios:**
- Logging in as a different user
- Copying to a fresh Windows installation
- Using downgraded browser versions

### **Browser preparation:**
- **Close Edge completely** (including background processes and WebView2)
- Use **exact same profile folder** (Default → Default, Profile 1 → Profile 1)

## Installation Path
C:\Users[USERNAME]\AppData\Local\Microsoft\Edge\User Data


**Default profile**: `User Data\Default\Login Data`

## Usage
1. Backup your Edge `User Data` folder
2. Make sure you have pointed to the correct path and run the script
 
## Disclaimer
**This tool works for Chromium-based browsers** (Microsoft Edge, Google Chrome, etc.). Dedicated to those who "messed up" their backups. Use responsibly on your own data only. Unauthorized use on other systems may violate laws and privacy regulations.

---

**Status: v10 format only | Contributions welcome for newer formats**

