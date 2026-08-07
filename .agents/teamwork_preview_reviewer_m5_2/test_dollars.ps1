$files = @("Roadmap.md", "State.md", "context.md")
foreach ($f in $files) {
    $lines = Get-Content $f
    for ($i = 0; $i -lt $lines.Count; $i++) {
        $line = $lines[$i]
        $chars = $line.ToCharArray()
        $cnt = 0
        foreach ($c in $chars) {
            if ($c -eq '$') { $cnt++ }
        }
        if ($cnt % 2 -ne 0) {
            Write-Host "ODD DOLLAR: $f : $($i+1) : $line"
        }
    }
}
Write-Host "DOLLAR CHECK COMPLETE"
