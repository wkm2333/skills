param(
    [Parameter(Mandatory = $false)]
    [string[]]$Root,

    [Parameter(Mandatory = $false)]
    [datetime]$Since = (Get-Date).Date.AddDays(-(([int](Get-Date).DayOfWeek + 1) % 7)),

    [Parameter(Mandatory = $false)]
    [string]$Author
)

$ErrorActionPreference = 'Stop'
$scanStopwatch = [System.Diagnostics.Stopwatch]::StartNew()
$repositories = [System.Collections.Generic.List[string]]::new()

if ($Root -and $Root.Count -gt 0) {
    $scanRoots = $Root | ForEach-Object {
        (Resolve-Path -LiteralPath $_).Path
    }
} else {
    $scanRoots = [System.IO.DriveInfo]::GetDrives() |
        Where-Object { $_.IsReady -and $_.DriveType -eq [System.IO.DriveType]::Fixed } |
        ForEach-Object { $_.RootDirectory.FullName }
}
$scanRoots = @($scanRoots)

foreach ($scanRoot in $scanRoots) {
    if (Test-Path -LiteralPath (Join-Path $scanRoot '.git\HEAD')) {
        $repositories.Add($scanRoot)
    }
}

$rg = Get-Command rg -ErrorAction SilentlyContinue
if ($rg) {
    $previousErrorActionPreference = $ErrorActionPreference
    $ErrorActionPreference = 'SilentlyContinue'
    $heads = (& $rg.Source --hidden --no-ignore --files -g '**/.git/HEAD' @scanRoots 2>$null)
    $ErrorActionPreference = $previousErrorActionPreference

    foreach ($head in $heads) {
        $repositories.Add((Split-Path -Parent (Split-Path -Parent $head)))
    }
} else {
    foreach ($scanRoot in $scanRoots) {
        Get-ChildItem -LiteralPath $scanRoot -Directory -Force -Recurse -Filter '.git' -ErrorAction SilentlyContinue |
            Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'HEAD') } |
            ForEach-Object { $repositories.Add($_.Parent.FullName) }
    }
}

$repositories = $repositories | Sort-Object -Unique
$scanStopwatch.Stop()
$results = [System.Collections.Generic.List[object]]::new()
$noisePatterns = @(
    '(^|/)\.pnpm-store(/|$)',
    '(^|/)node_modules(/|$)',
    '(^|/)\.idea(/|$)',
    '(^|/)\.vscode(/|$)',
    '(^|/)(dist|build|coverage)(/|$)',
    '(^|/)\.DS_Store$',
    '(^|/)Thumbs\.db$',
    '\.iml$'
)

foreach ($repo in $repositories) {
    $repoAuthor = $Author
    if ([string]::IsNullOrWhiteSpace($repoAuthor)) {
        $repoAuthor = (& git -c "safe.directory=$repo" -C $repo config user.email 2>$null)
        if ([string]::IsNullOrWhiteSpace($repoAuthor)) {
            $repoAuthor = (& git -c "safe.directory=$repo" -C $repo config user.name 2>$null)
        }
    }

    $logArgs = @(
        '-c', "safe.directory=$repo", '-C', $repo, 'log',
        "--since=$($Since.ToString('o'))",
        '--no-merges',
        '--date=iso-strict',
        '--pretty=format:__COMMIT__%n%H%n%ad%n%an%n%ae%n%s%n%b',
        '--numstat'
    )
    if (-not [string]::IsNullOrWhiteSpace($repoAuthor)) {
        $logArgs += "--author=$repoAuthor"
    }

    $previousErrorActionPreference = $ErrorActionPreference
    $ErrorActionPreference = 'SilentlyContinue'
    $log = (& git @logArgs 2>$null) -join "`n"
    $statusLines = @(& git -c "safe.directory=$repo" -c core.quotepath=false -C $repo status --short 2>$null)
    $ErrorActionPreference = $previousErrorActionPreference

    $filteredStatusLines = foreach ($statusLine in $statusLines) {
        if ([string]::IsNullOrWhiteSpace($statusLine) -or $statusLine.Length -lt 4) {
            continue
        }

        $relativePath = $statusLine.Substring(3).Trim('"').Replace('\', '/')
        if ($relativePath.Contains(' -> ')) {
            $relativePath = ($relativePath -split ' -> ', 2)[1].Trim('"')
        }

        $isNoise = $false
        foreach ($pattern in $noisePatterns) {
            if ($relativePath -match $pattern) {
                $isNoise = $true
                break
            }
        }
        if ($isNoise) {
            continue
        }

        $candidatePath = [System.IO.Path]::GetFullPath((Join-Path $repo $relativePath.TrimEnd('/')))
        $candidatePrefix = $candidatePath.TrimEnd('\') + '\'
        $isNestedRepository = @($repositories | Where-Object {
            $_ -ne $repo -and (
                $_.TrimEnd('\') -eq $candidatePath.TrimEnd('\') -or
                $_.StartsWith($candidatePrefix, [System.StringComparison]::OrdinalIgnoreCase)
            )
        }).Count -gt 0
        if ($isNestedRepository) {
            continue
        }

        $statusLine
    }
    $status = @($filteredStatusLines) -join "`n"

    if (-not [string]::IsNullOrWhiteSpace($log) -or -not [string]::IsNullOrWhiteSpace($status)) {
        $results.Add([pscustomobject]@{
            repository = $repo
            authorFilter = $repoAuthor
            since = $Since.ToString('o')
            gitLogWithNumstat = $log
            workingTreeStatus = $status
        })
    }
}

[pscustomobject]@{
    scan = [pscustomobject]@{
        roots = @($scanRoots)
        elapsedSeconds = [math]::Round($scanStopwatch.Elapsed.TotalSeconds, 2)
        repositoryCount = @($repositories).Count
        reportingSince = $Since.ToString('o')
    }
    repositoriesWithActivity = $results
} | ConvertTo-Json -Depth 6
