param(
    [string]$Path = (Join-Path $PSScriptRoot "ProiectDemografie_Valcea_2014_2024.xlsx")
)
$ErrorActionPreference = "Stop"
$Path = (Resolve-Path $Path).Path
Write-Output "Se deschide în Excel: $Path"
$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false
$xl.DisplayAlerts = $false
try {
    $wb = $xl.Workbooks.Open($Path, $false, $false)
    $xl.CalculateFullRebuild()
    $wb.Save()
    $wb.Close($false)
    Write-Output "Recalculare completă și salvare OK."
} finally {
    $xl.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl) | Out-Null
}
