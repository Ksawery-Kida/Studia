arr = ['KR5233F', 'PO6987E', 'KR16179', 'BI7192L', 'KK12255',
      'WA7930T', 'SK6922I', 'KK61108', 'KR90538', 'BI8052Q',
      'KK54985', 'LU4864U']
count = 1
for c in arr: 
    if c.startswith('KR'):
        print(f"{count}. {c} - Kraków")
        count += 1