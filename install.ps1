param(
  [ValidateSet("antigravity", "codex", "claude", "agents", "all")]
  [string]$Target = "antigravity"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSrc = Join-Path $RepoRoot "skills"

function Copy-SkillsTo($DestDir) {
  New-Item -ItemType Directory -Force -Path $DestDir | Out-Null
  $skillDirs = Get-ChildItem $SkillsSrc -Directory
  $skillDirs | ForEach-Object {
    Copy-Item -Path $_.FullName -Destination (Join-Path $DestDir $_.Name) -Recurse -Force
  }
  Write-Host "[+] Copied $($skillDirs.Count) skills to $DestDir"
}

if ($Target -in @("antigravity", "all")) {
  $PluginDir = Join-Path $env:USERPROFILE ".gemini\config\plugins\ctf-suite"
  New-Item -ItemType Directory -Force -Path $PluginDir | Out-Null
  Copy-Item -Path "$RepoRoot\plugin.json","$RepoRoot\README.md","$RepoRoot\AGENTS.md","$RepoRoot\INSTALL_PROMPT.md","$RepoRoot\skills.claude-red.json" -Destination $PluginDir -Force
  Copy-Item -Path "$RepoRoot\rules","$RepoRoot\skills","$RepoRoot\scripts" -Destination $PluginDir -Recurse -Force
  Write-Host "[+] Installed Antigravity plugin at $PluginDir"
}

if ($Target -in @("codex", "all")) {
  $CodexDir = Join-Path $env:USERPROFILE ".codex"
  Copy-SkillsTo (Join-Path $CodexDir "skills")
  Copy-Item -Path (Join-Path $RepoRoot "AGENTS.md") -Destination (Join-Path $CodexDir "AGENTS.md") -Force
  Write-Host "[+] Installed Codex global AGENTS.md at $CodexDir\AGENTS.md"
}

if ($Target -in @("claude", "all")) {
  Copy-SkillsTo (Join-Path $env:USERPROFILE ".claude\skills")
}

if ($Target -in @("agents", "all")) {
  Copy-SkillsTo (Join-Path (Get-Location) ".agents\skills")
  Copy-Item -Path (Join-Path $RepoRoot "AGENTS.md") -Destination (Join-Path (Get-Location) "AGENTS.md") -Force
  Write-Host "[+] Copied AGENTS.md to current workspace"
}
