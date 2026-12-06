# Rebuilds downloads/<skill>.zip for every everyday skill, with the folder at the top of the zip
# (the layout the Claude app expects). Run from the repo root after changing a skill:
#   pwsh tools/build-downloads.ps1
$skills = "scam-check", "paperwork-helper", "subscription-checker", "conversation-practice",
          "meal-planner", "purchase-advisor", "job-search", "homework-helper", "moving-helper", "aquarium-helper", "construction-helper", "car-mechanic", "accountant", "medical-advisor", "legal-advisor", "aviation-advisor", "software-engineer", "chef", "financial-advisor"
$root = Split-Path $PSScriptRoot -Parent
New-Item -ItemType Directory -Force "$root/downloads" | Out-Null
foreach ($s in $skills) {
    Compress-Archive -Path "$root/$s" -DestinationPath "$root/downloads/$s.zip" -Force
}
Get-ChildItem "$root/downloads" -Filter *.zip | Select-Object Name, Length
