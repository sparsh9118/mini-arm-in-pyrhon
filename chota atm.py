import sys, time 
users = {
    "1212": {"name": "sparsh gupta","pin":"12","bal": 50000000},
    "1213": {"name": "renu gupta","pin":"13","bal": 50000000},
    "1214": {"name": "yogita gupta","pin":"14","bal": 50000000},
    "1215": {"name": "adarsh gupta","pin":"14","bal": 50000000},
}
def slow(txt):
    for c in txt: print(c,end='', flush=True); time.sleep(0.02)
    print()
def main():
    slow("\n===== WELCOME TO SPARSH BANK ATM =====")
    acc = input("acc no:")
    if acc not in users: return slow("account not fount.") or main()
    if input("pin: ") != users[acc]["pin"]: return slow("wromg pin!")
    slow(f"  WELCOME,{users[acc]['name']}!")
    while True:
        print("\n1.check bal 2.deposit 3.withdraw 4.transfer 5.change pin 6.exit")
        ch = input("choice:")
        u = users[acc]
        if ch=="1": slow(f"bal:  {u['bal']}")
        elif ch=="2":
            a=int(input("deposit:"))
            if a>0: u["bal"]+=a; slow(f"{a}deposited.")
        elif ch=="3":
           if 0<a<=u["bal"]: u["bal"]-=a; slow(f"{a} withdraw.")
           else: slow("insufficint bal.")
        elif ch=="4":
            r=input("receiver acc:")
            if r in users:
                a=int(input("amount:"))
                if 0<a<=u["bal"]:
                    u["bal"]-=a; users[r]["bal"]+=a
                    slow(f"{a} transfer to{users[r]['name']}")
                else: slow("receiver not.fount")
        elif ch=="5":
            old=input("old pin:")
            if old==u["pin"]:
                new=input("new 4-digit pin:")
                if len(new)==4 and new.isdigit(): u["pin"]=new; slow("pin changed")
                else: slow("wrong old pin.")
            else: slow("wrong old pin.")
        elif ch=="6": slow("thks you for using muit atm."); sys.exit()
        else: slow("invalid choice!")
main()
