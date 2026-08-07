$files = @("Roadmap.md", "State.md", "context.md")
$keywords = @("TODO", "TBD", "FIXME", "MOCK", "PLACEHOLDER", "STUB", "XXX", "HACK")

foreach ($f in $files) {
    $lines = Get-Content $f
    for ($i = 0; $i -lt $lines.Count; $i++) {
        $line = $lines[$i]
        foreach ($kw in $keywords) {
            if ($line -match "(?i)\b$kw\b") {
                Write-Host "MATCH [$kw]: $f : $($i+1) : $line"
            }
        }
    }
}
Write-Host "PLACEHOLDER CHECK COMPLETE"
