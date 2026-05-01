# main.py

import pandas as pd
from agent.pipeline import process_ticket

df = pd.read_csv("data/support_tickets.csv")

outputs = []

for _, row in df.iterrows():
    result = process_ticket(row)
    outputs.append(result)

out_df = pd.DataFrame(outputs)
out_df.to_csv("output.csv", index=False)

print("✅ Done! Output saved to output.csv")