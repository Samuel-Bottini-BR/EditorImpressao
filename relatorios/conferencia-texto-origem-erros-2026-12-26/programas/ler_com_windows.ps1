# Le cada metade com o leitor de texto do proprio Windows (pt-BR, ja instalado). Nao abre janela.
# Uso: ler_com_windows.ps1 <pasta das metades>  -> um .tsv por metade: linha<TAB>x<TAB>y<TAB>larg<TAB>alt<TAB>palavra
# (Copiado da conferencia das Filosofias.)
param([string]$pasta)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
[void][Windows.Media.Ocr.OcrEngine,Windows.Foundation,ContentType=WindowsRuntime]
[void][Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
[void][Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics,ContentType=WindowsRuntime]
[void][Windows.Globalization.Language,Windows.Foundation,ContentType=WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Operacao($op, $tipo) { $t = $asTask.MakeGenericMethod($tipo).Invoke($null, @($op)); $t.Wait(); $t.Result }
$motor = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new('pt-BR'))
if ($null -eq $motor) { throw "o leitor de texto do Windows em portugues nao abriu" }
$n = 0
foreach ($f in Get-ChildItem $pasta -Filter *.png | Sort-Object Name) {
  $arq = Wait-Operacao ([Windows.Storage.StorageFile]::GetFileFromPathAsync($f.FullName)) ([Windows.Storage.StorageFile])
  $s = Wait-Operacao ($arq.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
  $dec = Wait-Operacao ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($s)) ([Windows.Graphics.Imaging.BitmapDecoder])
  $bmp = Wait-Operacao ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
  $r = Wait-Operacao ($motor.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])
  $sb = New-Object Text.StringBuilder; $i = 0
  foreach ($l in $r.Lines) { foreach ($p in $l.Words) { $b = $p.BoundingRect; [void]$sb.AppendLine("$i`t$([int]$b.X)`t$([int]$b.Y)`t$([int]$b.Width)`t$([int]$b.Height)`t$($p.Text)") }; $i++ }
  [IO.File]::WriteAllText(($f.FullName -replace '\.png$','.tsv'), $sb.ToString(), (New-Object Text.UTF8Encoding $false))
  $g = 0.0; if ($null -ne $r.TextAngle) { $g = [double]$r.TextAngle }   # a folha torta: o lugar das palavras vem endireitado por este angulo
  [IO.File]::WriteAllText(($f.FullName -replace '\.png$','.ang'), $g.ToString([Globalization.CultureInfo]::InvariantCulture))
  $s.Dispose(); $n++
}
"lidas: $n"
