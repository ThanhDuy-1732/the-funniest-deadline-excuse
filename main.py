from pathlib import Path

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
output = output_dir / "entry.txt"
output.write_text(
    "Sorry it's late. My kid changed my alarm to 7 p.m. and left a Post-it that said 'I fixed mornings.'",
    encoding="utf-8",
)
