# Monday report, as of 2026-11-02. Reads only the files the job sheet names.
$ErrorActionPreference = 'Stop'
$root = 'C:\Users\pc\Desktop\learn-mcp\learn-ai-at-work'
$out  = Join-Path $root 'step-21-recurring-work\work\runs\monday-report\2026-11-02'
$asOf = [datetime]'2026-11-02'

$inv  = Import-Csv "$root\copperleaf\invoices.csv"
$pay  = Import-Csv "$root\copperleaf\payments-week-44.csv"
$cust = Import-Csv "$root\copperleaf\customers.csv"
$corr = Import-Csv "$root\step-09-month-end-setup\work\month-end\corrections.csv"

$byId = @{}; $bal = @{}
foreach ($i in $inv) { $byId[$i.invoice_no] = $i; $bal[$i.invoice_no] = [decimal]$i.amount - [decimal]$i.amount_paid }
$custByName = @{}; $custById = @{}
foreach ($c in $cust) { $custByName[$c.name] = $c; $custById[$c.customer_id] = $c }

$payTotal = [decimal]0; foreach ($p in $pay) { $payTotal += [decimal]$p.amount }
$openBefore = [decimal]0; foreach ($i in $inv) { if ($i.status -ne 'Paid') { $openBefore += $bal[$i.invoice_no] } }

# corrections first: a person settled these
$corrPay = @{}; $appliedCorr = [decimal]0
foreach ($r in $corr) {
  $bal[$r.invoice_no] -= [decimal]$r.amount
  $appliedCorr += [decimal]$r.amount
  if (-not $corrPay.ContainsKey($r.payment_id)) { $corrPay[$r.payment_id] = @() }
  $corrPay[$r.payment_id] += $r
}

# exact matches: reference is an invoice number, payer is that customer, amount equals the open amount
$matched = @{}; $exactSum = [decimal]0; $exactN = 0; $fellThrough = @()
foreach ($p in $pay) {
  if ($corrPay.ContainsKey($p.payment_id)) { continue }
  $iid = $p.reference; $ok = $false
  if ($byId.ContainsKey($iid)) {
    $i = $byId[$iid]; $c = $custByName[$p.payer_name]
    if ($i.status -eq 'Open' -and $c -ne $null -and $c.customer_id -eq $i.customer_id -and $bal[$iid] -eq [decimal]$p.amount -and -not $matched.ContainsKey($iid)) { $ok = $true }
  }
  if ($ok) { $matched[$iid] = $p.payment_id; $bal[$iid] -= [decimal]$p.amount; $exactSum += [decimal]$p.amount; $exactN++ }
  else { $fellThrough += $p }
}
$unallocated = $payTotal - $exactSum - $appliedCorr

# ageing
$bands = [ordered]@{ 'not yet due' = [decimal]0; '1 to 30' = [decimal]0; '31 to 60' = [decimal]0; '61 to 90' = [decimal]0; 'over 90' = [decimal]0 }
$disputedTotal = [decimal]0; $openNow = [decimal]0; $aged = @(); $bandSum = [decimal]0
foreach ($i in $inv) {
  $b = $bal[$i.invoice_no]
  if ($b -le 0 -or $i.status -eq 'Paid') { continue }
  $openNow += $b
  if ($i.status -eq 'Disputed') { $disputedTotal += $b; continue }
  $days = 0
  if ([datetime]$i.due_date -lt $asOf) { $days = ($asOf - [datetime]$i.due_date).Days }
  $band = if ($days -le 0) { 'not yet due' } elseif ($days -le 30) { '1 to 30' } elseif ($days -le 60) { '31 to 60' } elseif ($days -le 90) { '61 to 90' } else { 'over 90' }
  $bands[$band] += $b; $bandSum += $b
  $aged += [pscustomobject]@{ customer_id = $i.customer_id; customer_name = $custById[$i.customer_id].name; invoice_no = $i.invoice_no; due_date = $i.due_date; days_overdue = $days; band = $band; open_amount = $b.ToString('0.00') }
}

# balances against limits, hold triggers
$hold = @()
foreach ($c in $cust) {
  $balance = [decimal]0; $oldest = 0
  foreach ($i in $inv) {
    if ($i.customer_id -ne $c.customer_id) { continue }
    $b = $bal[$i.invoice_no]
    if ($b -le 0 -or $i.status -eq 'Paid') { continue }
    $balance += $b
    $d = 0; if ([datetime]$i.due_date -lt $asOf) { $d = ($asOf - [datetime]$i.due_date).Days }
    if ($d -gt $oldest) { $oldest = $d }
  }
  $over = $balance -gt ([decimal]$c.credit_limit * 1.1)
  if ($oldest -gt 60 -or $over) {
    $why = @()
    if ($oldest -gt 60) { $why += "an invoice $oldest days overdue (more than 60)" }
    if ($over) { $why += "balance $($balance.ToString('0.00')) is more than 10 percent over the $($c.credit_limit) limit" }
    $hold += [pscustomobject]@{ customer_id = $c.customer_id; customer_name = $c.name; trigger = ($why -join '; '); balance = $balance.ToString('0.00'); credit_limit = $c.credit_limit }
  }
}

Write-Output "=== CONTROL TOTALS ==="
Write-Output ("payments in:        {0:N2} ({1} rows)" -f $payTotal, $pay.Count)
Write-Output ("open before:       {0:N2}" -f $openBefore)
Write-Output ("exact matches:     {0:N2} ({1})" -f $exactSum, $exactN)
Write-Output ("corrections:       {0:N2}" -f $appliedCorr)
Write-Output ("applied:           {0:N2}" -f ($exactSum + $appliedCorr))
Write-Output ("unallocated:       {0:N2}" -f $unallocated)
Write-Output ("applied+unall:     {0:N2}  (must equal payments in)" -f ($exactSum + $appliedCorr + $unallocated))
Write-Output ("open now:          {0:N2}" -f $openNow)
foreach ($k in $bands.Keys) { Write-Output ("band {0}: {1:N2}" -f $k, $bands[$k]) }
Write-Output ("bands total:       {0:N2}" -f $bandSum)
Write-Output ("disputed:          {0:N2}" -f $disputedTotal)
Write-Output ("bands+disputed:    {0:N2}  (must equal open now)" -f ($bandSum + $disputedTotal))
Write-Output ""
Write-Output "=== payments that did not match exactly (not corrections) ==="
$fellThrough | ForEach-Object { "{0} {1} {2} {3}" -f $_.payment_id, $_.payer_name, $_.amount, $_.reference }
Write-Output ""
Write-Output "=== hold triggers ==="
$hold | ForEach-Object { "{0} {1}: {2} (balance {3} of {4})" -f $_.customer_id, $_.customer_name, $_.trigger, $_.balance, $_.credit_limit }
Write-Output ""
Write-Output "=== 45-day final-notice stage and above ==="
$aged | Where-Object { [int]$_.days_overdue -ge 45 } | Sort-Object { [int]$_.days_overdue } | ForEach-Object { "{0} {1} {2} days, {3}" -f $_.invoice_no, $_.customer_name, $_.days_overdue, $_.open_amount }

$aged | Sort-Object { [int]$_.days_overdue } | Export-Csv "$out\aged.csv" -NoTypeInformation
$hold | Export-Csv "$out\holds.csv" -NoTypeInformation

Write-Output ""
Write-Output "=== five largest balances against limits (after this week's payments) ==="
$rows = foreach ($c in $cust) {
  $s = [decimal]0
  foreach ($i in $inv) { if ($i.customer_id -eq $c.customer_id -and $i.status -ne 'Paid' -and $bal[$i.invoice_no] -gt 0) { $s += $bal[$i.invoice_no] } }
  $lim = [decimal]$c.credit_limit; $sh = 0; if ($lim -gt 0) { $sh = [math]::Round(100 * $s / $lim, 1) }
  [pscustomobject]@{ name = $c.name; balance = $s.ToString('0.00'); limit = $c.credit_limit; share = $sh }
}
$rows | Sort-Object { [decimal]$_.balance } -Descending | Select-Object -First 5 | Format-Table -AutoSize
