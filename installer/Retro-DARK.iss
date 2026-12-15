#ifndef AppVersion
#define AppVersion "1.0.0"
#endif

[Setup]
AppId={{9E05DFA2-7659-4C54-99C1-396737A13E29}
AppName=Retro-DARK
AppVersion={#AppVersion}
AppPublisher=Retro-DARK
DefaultDirName={localappdata}\Programs\Retro-DARK
DefaultGroupName=Retro-DARK
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\release
OutputBaseFilename=Retro-DARK-Setup-{#AppVersion}
SetupIconFile=..\build\retro-dark.ico
UninstallDisplayIcon={app}\Retro-DARK.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Files]
Source: "..\dist\Retro-DARK\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Retro-DARK"; Filename: "{app}\Retro-DARK.exe"
Name: "{autodesktop}\Retro-DARK"; Filename: "{app}\Retro-DARK.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Retro-DARK.exe"; Description: "Launch Retro-DARK"; Flags: nowait postinstall skipifsilent
