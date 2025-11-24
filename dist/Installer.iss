; ----------------------------------------
; ImageConvert Installer Script
; ----------------------------------------
[Setup]
AppName=ImageConvert
AppVersion=1.0
DefaultDirName={pf}\ImageConvert
DefaultGroupName=ImageConvert
OutputDir=InstallerOutput
OutputBaseFilename=ImageConvertSetup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=no
AllowNoIcons=yes
UninstallDisplayIcon={app}\ImageConvert.exe
SetupIconFile=Z:\dist\ImageConvert_ICO.ico
WizardSmallImageFile=Z:\dist\ImageConvert_Banner.bmp
WizardImageFile=Z:\dist\ImageConvert_Banner.bmp

; Developer info
AppPublisher=CoveWolf
VersionInfoCompany=CoveWolf
VersionInfoCopyright=© 2025 CoveWolf
AppPublisherURL=https://go.covewolf.com/imageconvert
AppSupportURL=https://go.covewolf.com/imageconvert
AppUpdatesURL=https://go.covewolf.com/imageconvert

; ----------------------------------------
; Files to install
; ----------------------------------------
[Files]
; Main executable
Source: "Z:\dist\ImageConvert.exe"; DestDir: "{app}"; Flags: ignoreversion
; Custom icon file
Source: "Z:\dist\ImageConvert_ICO.ico"; DestDir: "{app}"; Flags: ignoreversion

; ----------------------------------------
; Shortcuts
; ----------------------------------------
[Icons]
; Start Menu shortcut
Name: "{group}\ImageConvert"; Filename: "{app}\ImageConvert.exe"; IconFilename: "{app}\ImageConvert_ICO.ico"

; Desktop shortcut (created by default)
Name: "{userdesktop}\ImageConvert"; Filename: "{app}\ImageConvert.exe"; IconFilename: "{app}\ImageConvert_ICO.ico"; Tasks: desktopicon

; Send To shortcut
Name: "{userappdata}\Microsoft\Windows\SendTo\ImageConvert"; Filename: "{app}\ImageConvert.exe"; IconFilename: "{app}\ImageConvert_ICO.ico"

; ----------------------------------------
; Tasks (optional for extra icons)
; ----------------------------------------
[Tasks]
Name: desktopicon; Description: "Create a desktop icon"; GroupDescription: "Additional icons:"
