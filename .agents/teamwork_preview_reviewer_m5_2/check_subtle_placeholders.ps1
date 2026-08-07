$files = @("Roadmap.md", "State.md", "context.md")
$patterns = @("to be decided", "to be added", "to be completed", "dummy", "facade", "hardcoded", "sample data", "not yet implemented", "wip")

foreach ($f in $files) {
    $lines = Get-Content $f
    for ($i = 0; $i -lt $lines.Count; $i++) {
        $line = $lines[$i]
        foreach ($p in $patterns) {
            if ($line -match "(?i)$p") {
                Write-Host "MATCH [$p]: $f : $($i+1) : $line"
            }
        }
    }
}
Write-Host "SUBTLE CHECK COMPLETE"
