class Aluno:
   def __init__(self, nome, matricula, notas):
       lista = []
       self.nome = nome
       self.matricula = matricula
       self.notas = notas
       
   def calcular_media(self):
       media =  sum(self.notas) / len(self.notas)
       
       return media
   
   def foi_aprovado(self):
       media = self.calcular_media()
       if media >= 7:
           print(f"Foi aprovado com a média de {media}")
       else:
           print(f"Foi reprovado com a média de {media}") 
           
aluno1 = Aluno('Moisés', 123, [10, 5, 7, 2])
aluno1.foi_aprovado()