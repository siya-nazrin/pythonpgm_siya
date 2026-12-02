num={"a":50,"b":20,"c":40,"d":10}
print(dict(sorted(num.items(),key=lambda x:x[1])))
print(dict(sorted(num.items(),key=lambda x:x[1],reverse=True)))
