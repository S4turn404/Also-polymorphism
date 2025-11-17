class KFC:
   def recipie(self):
      pass
   def kitchen(self):
      pass
   
class food(KFC):
   def recipie(self):
      print("We use chicen.")
   def kitchen(self):
      print("We use a kitchen.")


a = food()
a.recipie()
a.kitchen()