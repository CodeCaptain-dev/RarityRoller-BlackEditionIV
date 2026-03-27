import random
import time
thing = 2
thing1 = 2
thing2 = 0
loser = 0
loser1 = 0
loser2 = 0
luck = 0
money = random.randint(5000,10000)
print("1 Credit = $5")
print("Welcome to Rarity Roller Black Edition")
print("This edition shows a bit of reality using a credit system.")
print("")
print("Known rarities are: Basic, Common, Uncommon, Rare, Epic, Legendary, Mythic")
print("")
print("If you get a rarity, you will also get the rarity tiers below it.")
print("")
print("There are more secret rarities you can find.")
print("")
print("Good luck, you will need it.")
print("-------------------------------------------------")
print("Hold Enter or Press R to Roll")
print("")
print("You have " + str(money) + " Credits")
while True:
 if money <= -50 and thing2 > 0 and loser == 0:
    money=money+500
    thing2 = thing2-1000000000000
    print("")
    print("revive used")
    print("credits = "+ str(money))
    loser1 = loser1+1
 elif money<=-50 and loser2 > 0:
     print("I guess you were just unlucky")
     break
 elif money <= -50 and loser1 == 1:
     print("you still lost with a revive? thats just pathetic")
     print("time for you to go to a bigger place called 'the streets'")
     break
 elif money <= -50 and loser == 1:
     print("")
     print("HA HA HA HA you fell for my scheme, did ya really think I would actually give you enough credits to cash out? its time for you to go to a bigger place called 'the streets' ")
     break
 elif money <= -50 and thing2 == 0 and loser1 == 0 and loser2 == 0:
    print("")
    print("bro is in debt")
    print("time for you to go to a bigger place called 'the streets'")
    break
 elif money <= -30 and thing > 0:  
  print("")
  print("so this is the secret shop so buy something! 1 = 10 credits(gives 200 credits), 2 = 15 credits( gain 300 credits)")
  print("there is option 3 which gives you a single revive(so don't buy it twice) if you go below -50 and option 4 which gives you enough credits to cash out.")
  print("There is also option 5 which gives you 300 credits and multiplys the amount of credits you have by -2,-1,0,1,2,or 3 (just type 1, 2, 3, 4, or 5)")
  id1 = input("<please type in one of the options available> ")
  id1 = id1.upper()
  if id1 == "1":
      money = money-10
      money = money+200
      thing = thing-1
  elif id1 == "2":
      money = money-15
      money = money+300
      thing=thing-1
  elif id1 == "3":
     thing2 = thing2+1
     thing = thing-1
     money = money+250
  elif id1 == "4":
      money = money-3000000000
      loser = loser+1
  elif id1 == "5":
    multi = random.randint(1,6)
    money = money+400
    thing = thing-1
    if multi == 1:
         money = money*-2
         loser2 = loser2+1
         print("too bad")
         print(money)
    elif multi == 2:
         money = money*-1
         loser2 = loser2+1
         print("too bad")
         print(money)
    elif multi == 3:
         money = money*0
         print("your money has been reset so you have 0 credits")
    elif multi == 4:
         money = money*1
         print("wow nothing happened")
         print(money)
    elif multi == 5:
         money = money*2
         print(money)
         print(" wow you got lucky!")
    elif multi ==6:
        money=money*3
        print(money)
        print("wow you got lucky!")
         
  else:
      money = money-30
      thing = thing-1
 elif money >= 8500 and thing1 > 0:
    print("")
    print("Credits = " + str(money))
    print('Cashout?')
    print("")
    cashout = input('<Enter Y/N>')
    print("you may need to press n and enter twice")
    total = 0
    total = money * 5
    cashout = cashout.upper()
    if cashout == 'Y':
     print("Cashed Out")
     print(f'Earned ${total}')
     print("You won!")
     break
    elif cashout == 'N':
     print('Cashout Cancelled')
     thing1 = thing1-1
 else:
    iput = ""
    iput == input()
    print("Credits = " + str(money))
    if iput == "r" or "R":
          print("")
          print("Rolling...")
          print("")
          print("")
          common = random.randint(1,2)
          if common == 1:
              print("Roll Complete")
              print("Final Rarity = Basic, 50%")
              print("-5 Credits")
              money = money-5
              print(money)
              print("")
              uncommon = random.randint(1,2)
          if common == 2:
              print("Roll Complete")
              print("Final Rarity = Common, 50%")
              print("-2 Credits")
              money = money-2
              print(money)
              print("")
              uncommon = random.randint(1,2)
         
              if uncommon == 2:
                      print("")
                      print("Roll Complete")
                      print("Final Rarity = Uncommon, 25%")
                      print("2 Credits")
                      money = money+2
                      print(money)
                      print("")
                      rare = random.randint(1,2)
                   
     
                      if rare == 2:
                          print("")
                          print("Roll Complete")
                          print("Final Rarity = Rare, 12.5%")
                          print("5 Credits")
                          print("")
                          money = money+5
                          print(money)
                          super_rare = random.randint(1,2)
     
                          if super_rare == 2:
                              print("")
                              print("Roll Complete")
                              print("Final Rarity = Super Rare, 6.25%")
                              print("+10 Credits")
                              money = money+10
                              print(money)
                              print("")
                              epic = random.randint(1,2)
     
                              if epic == 2:
                                  print("")
                                  print("Roll Complete")
                                  print("Final Rarity = Epic, 3.125%")
                                  print("+15 Credits")
                                  money = money + 15
                                  print(money)
                                  print("")
                                  legendary = random.randint(1,2)
                                  thing1 = thing1+0.5
                         
                                  if legendary == 2:
                                      print("")
                                      print("Roll Complete !RARITY ALERT!")
                                      print("Final Rarity = Legendary, 1.56%")
                                      print("+50 Credits")
                                      money = money+50
                                      print(money)
                                      print("")
                                      mythic = random.randint(1,2)
     
                                      if mythic == 2:
                                          print("")
                                          print("Roll Complete !RARITY ALERT!")
                                          print("Final Rarity = Mythic, 0.78%")
                                          print("+75 Credits")
                                          money = money+75
                                          print(money)
                                          print("")
                                          exotic = random.randint(1,2)
     
                                          if exotic == 2:
                                              print("")
                                              print("Roll Complete !RARITY ALERT!")
                                              print("Final Rarity = Exotic, 0.39%")
                                              print("+100 Credits")
                                              money = money+100
                                              print(money)
                                              print("")
                                              insane = random.randint(1,2)
     
                                              if insane == 2:
                                                  print("")
                                                  print("Roll Complete !RARITY ALERT!")
                                                  print("Final Rarity = Insane, 0.195%")
                                                  print("+150 Credits")
                                                  money = money+150
                                                  print(money)
                                                  thing1 = thing1+0.5
















                                                  print("")
                                                  chroma = random.randint(1,2)
                                         
                                                  if chroma == 2:
                                                       print("")
                                                       print("Roll Complete !RARITY ALERT!")
                                                       print("Final Rarity = Chromatic, 0.0975%")
                                                       print("You have been playing this game a bit too much...")
                                                       print("+200 Credits")
                                                       money = money+200
                                                       print(money)
                                                       print("")
                                                       unreal = random.randint(1,2)
     
                                                       if unreal == 2:
                                                           print("")
                                                           print("Roll Complete !RARITY ALERT!")
                                                           print("Final Rarity = Unreal, 0.05%")
                                                           print("+250 Credits")
                                                           money = money+250
                                                           print(money)
                                                           nuclear = random.randint(1,2)
     
                                                           if nuclear == 2:
                                                              print("")
                                                              print("Roll Complete !RARITY ALERT!")
                                                              print("Final Rarity = Nuclear, 0.025%")
                                                              print("+300 Credits")
                                                              money = money+300
                                                              print(money)
                                                              print("")
                                                              alien = random.randint(1,2)
     
                                                              if alien == 2:
                                                                   print("")
                                                                   print("Roll Complete !RARITY ALERT!")
                                                                   print("Final Rarity = Alien, 0.0125%")
                                                                   print("375 Credits")
                                                                   money = money+375
                                                                   print(money)
                                                                   print("")
                                                                   uni = random.randint(1,2)
                                                                 
     
                                                                   if uni == 2:
                                                                       print("Roll Complete !RARITY ALERT!")
                                                                       print("Final Rarity = Universal")
                                                                       print("Final Rarity = 0.00625%")
                                                                       print("+450 Credits")
                                                                       money = money+450
                                                                       print(money)
                                                                       print("")
                                                                       error = random.randint(1,2)
     
                                                                       if error == 2:
                                                                          print("R0!! Co)*@#####")
                                                                          print("f!n@l R@arasity = Final Rarity")
                                                                          print("FATAL ERRORRDS")
                                                                          print("Traceback (most recent call last):")
                                                                          print("File main.py line 107")
                                                                          print("SyntaxError: 'break' outside loop")
                                                                          print("0.003125%")
                                                                          print("+500.234892nx2uewjhr Credits")
                                                                          money = money+500
                                                                          print(money)
                                                                          impossible = random.randint(1,2)








                                                                          if impossible == 2:
                                                                             print("")
                                                                             print("Roll Complete???????????")
                                                                             print("Final Rarity = Imposssible?")
                                                                             print("How did you get this?")
                                                                             print("0.0015625% Rarity")
                                                                             print("+1000 Credits, JACKPOT")
                                                                             money = money+1000000000000000000
                                                                             print("You won the jackpot" + money)
















                                                                             hacker = random.randint(0,0)
                                                                             
                                                                             if hacker == 2:
                                                                                  print("YOU DIRTY LITTLE CHEATER")
                                                                                  print("you went into the code and changed the random chance")
                                                                                  print("i purposely created this because one of my friends changed the code and got secret")
                                                                                  print("i must congratulate you")
                                                                                  print("rarity = null")
                                                                                  print("+-*/? Credits")
                                                                                  money = money+1
                                                                                  secret = random.randint(1,2)
   
                                                                                  if secret == 2:
                                                                                     print("???????")
                                                                                     print("????????")
                                                                                     print("0.00078125? ******** ERROR")
                                                                                     print("The Final Rarity has been revealed.")
                                                                                     print("After all of the time you have spent on this game.")
                                                                                     print("You have finally gained the secrets of this game.")
                                                                                     print("This game was meant for fun, but you...")
                                                                                     print("")
                                                                                     print("You took your luck and patience to the extreme to gain this rarity. ")
                                                                                     print("You have gone through the files and broke the firewall to gain this achievement.")
                                                                                     print("Congratulations...")
                                                                                     print("+99999999999999999999999999999999 Credits")
                                                                                     money = money+99999999999999
                                                                                     print("error")
                                                                                     time.sleep(1)
                                                                                     while True:
                                                                                         print("Congratulations...")
    else:
        print("error")
        print("error")
        print("error")
