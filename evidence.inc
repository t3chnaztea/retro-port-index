<h1>Did it work<span>?</span></h1>
<p>One race tells me I can start a race. I still want to know if I can finish a cup.</p>
</header><main class="guide">
<h2>How I score a report</h2>
<p>The score measures the evidence for a specific build and setup. Read the result first. If two people reproduce the same crash, that’s a 5/5 report of a broken build.</p>
<ol>
<li><strong>Project identified.</strong> I can point you to the author and target system.</li>
<li><strong>Inputs known.</strong> I know which edition you need or what the package includes.</li>
<li><strong>Setup documented.</strong> There's a specific version with instructions.</li>
<li><strong>Tested.</strong> Someone reported how far they got with that build on a named system.</li>
<li><strong>Reproduced.</strong> A second tester got the same result on a comparable setup.</li>
</ol>
<h2>What that looks like</h2>
<p>These are worked examples. Most entries still have setup notes only. I haven't scored every project.</p>
<h3><a href="saturn.html#sonic-cd-saturn">Sonic CD on Saturn</a></h3>
<p><strong>Full run with defects · 4/5.</strong> <a href="https://github.com/t3chnaztea/sonic-cd-saturn/issues/5">gooper1233 reported lost Time Stones</a> during a v0.085 run on a Japanese Saturn with SAROO. The <a href="https://github.com/t3chnaztea/sonic-cd-saturn/releases/tag/v0.086">v0.086 preview</a> addresses that bug. It gets <strong>3/5</strong> until someone repeats the test on hardware.</p>
<h3><a href="saturn.html#night-trap-saturn">Night Trap on Saturn</a></h3>
<p><strong>Good ending in Beetle Saturn · 4/5.</strong> I caught all 95 Augers in the emulator on v0.1.1. That same version gets <strong>3/5 on a real Saturn</strong>. A <a href="https://github.com/t3chnaztea/night-trap-saturn">CD-R report for v0.1.0</a> tells you about the older build.</p>
<h3><a href="gamecube.html#mario-kart-arcade-gp-2-gamecube">Mario Kart Arcade GP 2 on GameCube</a></h3>
<p><strong>Race reached · 4/5.</strong> I tested the original v1.0.0 image on a DOL-001 with CubeODE 1.2 and Swiss r2092. Clean Boot took me back to Swiss. These are the <a href="https://github.com/t3chnaztea/mario-kart-gp2-gamecube/blob/main/docs/hardware-test.md">settings that got me into a race</a>.</p>
<h3><a href="wii-u.html#sonic-cd-wii-u">Sonic CD on Wii U</a></h3>
<p><strong>Setup documented · 3/5.</strong> Clownacy gives the exact path for Data.rsdk in the <a href="https://github.com/Clownacy/Sonic-CD-11-Decompilation-Wii-U/releases/tag/wiiu-v1.0">wiiu-v1.0 instructions</a>. I'd like a report from someone who played it on a Wii U.</p>
<h2>What to send</h2>
<p>Tell me your game edition, build, console or emulator, loader, settings and last checkpoint. Include the steps that failed. A black screen with a version number is useful.</p>
<div class="links"><a href="https://github.com/t3chnaztea/retro-port-index/issues/new">Report a test</a><a href="index.html">Browse by system</a></div>
