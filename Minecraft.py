
import sqlite3
class Minecraft:
     def __init__(self, skins, fps, db_file: str = "minecraft.db"): #создали функцию передающую характеристики объекта майнкрафт
          self.skins = skins #список внутри объекта и объект файла и таблицы
          self.fps = fps
          self.file_db = db_file
          self.create_tables()
     def create_tables(self): 
         with sqlite3.connect(self.file_db) as conn: #открытие файла с переменной потом выполняется сама переменная и потом слхранит сам файл
           
              cur = conn.cursor() #вторая строка означает что мы передаём запрос объекта в таблицу
              cur.execute("""                       
                  CREATE TABLE IF NOT EXISTS skins ( 
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      name TEXT NOR NULL
                  ) 
              """) #создаём таблицу exists нужен чтоб при повторения  самой таблицы  было ошибки 
              cur.execute("""
                  CREATE TABLE IF NOT EXISTS fps (
                     skin INTEGER PRIMARY KEY AUTOINCREMENT,
                     value INTEGER NOT NULL
                  )
              """)
     def skins_show(self):
         if self.skins == "steve":
            print("скин стива")
         elif self.skins == "алех":
            print("скин алекса")
         else:
            print("неизвестно")
         with sqlite3.connect(self.file_db) as conn:
             cur = conn.cursor()
             cur.execute("INSERT INTO skins (name) VALUES(?)", (self.skins,))
     def fps_show(self):
          if self.fps == "фпсик":
             print("300 фпс")
          else:
             print(f"{self.fps} фпс")
          with sqlite3.connect(self.file_db) as conn:
              cur = conn.cursor()
              cur.execute("INSERT INTO fps (value) Values (?)", (self.fps,))
     def show_oll(self):
         with sqlite3.connect(self.file_db) as conn:
            cur = conn.cursor()
            print("Skins", cur.execute("SELECT * FROM Skins").fetchall())
            print("FPS", cur.execute("SELECT * FROM FPS").fetchall())
igrok1 = Minecraft("steve", 300)
igrok2 = Minecraft("alex", 60)
igrok1.skins_show()
igrok1.fps_show()
igrok2.skins_show()
igrok2.fps_show()
igrok1.show_oll()
