with open("source.txt","r")as src, open("odd.txt","w")as dst:
  for no, line in enumerate(src,start=1):
    if no%2==1:
      dst.write(line)
with open("odd.txt")as f:
  print(f.read())
