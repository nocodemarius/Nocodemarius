# Marius Lutter

I build software in Berlin and study mathematics at Humboldt University. I’m particularly interested in how to tell when an automated decision needs a second look.

[Python sample](https://github.com/nocodemarius/Nocodemarius/blob/main/experiments/portrait-svd/reconstruct.py) · [Interactive demo](https://mariuslutter.com/en/experiments/svd) · [Portfolio](https://mariuslutter.com/) · [LinkedIn](https://www.linkedin.com/in/marius-lutter-704114221/)

### [Reconcile](https://mariuslutter.com/en/payment-automation) · Payment matching

What happens when someone pays an invoice from a different bank account? I built a Python pipeline for an online retailer that matches **90–95% of incoming payments** automatically. When the evidence is ambiguous, the finance team can inspect the suggested match before it reaches Pixi.

I used AWS Lambda, S3 and Snowflake to bring bank statements and invoices together. The team went from about 180 hours of manual work a month to 8–10 hours a week.

### [HeyAva](https://mariuslutter.com/en/projects/heyava) · Childcare search

I co-founded HeyAva so parents could search **55,000+ childcare provider profiles** and request a place at several centers at once. I worked on the provider portal, API access and row-level security in Supabase.

### [A portrait, one rank at a time](https://mariuslutter.com/en/experiments/svd) · Interactive demo

My bachelor’s thesis looks at low-rank approximation and compact operators. In this experiment, you can reconstruct my portrait one term at a time. At rank 8, you can already see my glasses. The relative Frobenius error is 6.76%.

[Reproduce the experiment with NumPy and Pillow](https://github.com/nocodemarius/Nocodemarius/tree/main/experiments/portrait-svd)
