<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-channel-reseller-partner-enablement.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-channel-reseller-partner-enablement'
)

$ErrorActionPreference = 'Stop'
$SkillId = '373'
$SkillSlug = 'sal-channel-reseller-partner-enablement'
$RepoUrl = 'https://github.com/vbc-official/sal-channel-reseller-partner-enablement.git'

$RequiredInputs = @(
    @{ Field = 'Partner Types & Economics'; Detail = 'Referral vs. Reseller vs. Services/SI tiers, margin/rev-share %, and discount rules.' },
    @{ Field = 'Deal Registration Policy'; Detail = 'Eligibility criteria, approval SLA, protection window (e.g., 90 days), and conflict resolution.' },
    @{ Field = 'Direct vs. Channel RoE'; Detail = 'Compensation neutrality rules for direct AEs working with partner-sourced deals.' },
    @{ Field = 'Partner Enablement Assets'; Detail = 'Co-brandable pitch deck, ICP sheet, demo video, and pricing/quoting guide.' }
)
$Checklist = @(
    'Partner Program Guide (tiers, margins, deal registration SLA, Rules of Engagement).',
    'AE-Partner compensation neutrality policy.',
    'Partner-in-a-Box enablement kit (deck, ICP sheet, demo guide, services playbook).',
    'Partner activation scorecard tracking deal registrations and sourced ARR.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Enabling Reseller and Agency Partners with Co-Selling Playbooks'
            Category = 'Sales, CRM & Customer Success'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
