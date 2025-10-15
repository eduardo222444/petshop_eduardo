print("=== Sistema Integrado lunysse")
 
HORARIOS FUNCIONAMENTO = (
    (8,0), (9,0), (10,), (11,0),
    (14,0), (15,0), (16,0), (17,0)
)
 
ESPECIALIDADE = {
    "Psicologia Geral", "Psiquiatria", "Terapia Familiar",
    "NeuroPsicologia", "Terapia Cognitiva Comportamental"
}
 
pacientes_db = [
    {
        "id": "001",
        "nome": "Ana Silva",
        "idade": 25,
        "telefone": "(11) 9 9854-1342"
        "especialidade_preferida"= "Psicologia Geral",
        "consultas":[
            {"data": "15/03/2025", "tipo": "Psicologia Geral","valor": 200},
            {"data": "25/03/2025", "tipo": "Psicologia Geral", "valor": 100}
        ]
    },
    {
        "id": "002",
        "nome": "Maria da Silva",
        "idade": 25,
        "telefone": "(11) 9 9854-1342"
        "especialidade_preferida"= "Psicologia Geral",
        "consultas":[
            {"data": "18/03/2025", "tipo": "Psicologia Geral","valor": 100},
            {"data": "20/03/2025", "tipo": "Psicologia Geral", "valor": 100}
        ]
    }
]
 
def gerar_relatorio_completo():
    total_paciente = len(pacientes_db)
    total_consultas = sum(len(p["consultas"])for p in pacientes_db)
   
    print(f"total de pacientes: {total_pacientes}")
    print(f"total de consultas: {total_consultas}")
   
gerar_relatorio_completo
 