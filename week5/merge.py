scores={"Mia":48,"Leo":71}
updates={"Mia":56, "Ana":45}

merged= {**scores,**updates}
priority= {name:score for name,score in merged.items() if score>=50}

print(priority)