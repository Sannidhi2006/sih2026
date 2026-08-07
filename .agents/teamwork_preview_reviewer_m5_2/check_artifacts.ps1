$root = "c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
$artifacts = @(
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "State.md",
    "context.md",
    "review_analysis.md",
    "idea.md",
    "anonymized_analytics_schema.json",
    "w3c_open_badges_schema.json",
    "digilocker_api_setu_payload.json",
    "micro_proof_schema.json"
)

foreach ($art in $artifacts) {
    $fullPath = Join-Path $root $art
    $exists = Test-Path $fullPath
    if ($exists) {
        $first10 = Get-Content $fullPath -Head 10 -ErrorAction SilentlyContinue
        $verLine = $first10 | Where-Object { $_ -match "Document Version" -or $_ -match "Version" }
        Write-Host "EXISTS: $art | Header: $verLine"
    } else {
        Write-Host "MISSING: $art"
    }
}
