import pandas as pd
funcionarios = {
    "nome": [
        "Ana Souza", "Bruno Lima", "Carla Ferreira", "Diego Santos", "Eduarda Nascimento",
        "Felipe Almeida", "Giovana Ramos", "Henrique Costa", "Isabela Araujo", "João Pereira",
        "Karina Oliveira", "Lucas Rodrigues", "Mariana Machado", "Nathan Silva", "Olívia Barbosa"
    ],
    "unidade": [
        2, 1, 3, 2, 1,
        3, 1, 2, 3, 1,
        2, 3, 1, 3, 2
    ],
    "escala_noturna": [
        False, True, False, True, False,
        True, False, True, False, True,
        False, True, False, True, False
    ],
    "vendas": [
        18754.32, 24321.89, 19876.45, 27543.22, 15789.66,
        29123.10, 22345.99, 26789.40, 19456.78, 28345.55,
        17654.12, 23876.99, 20543.70, 29654.88, 18321.44
    ]
}
 # ex 001            //--//

#Dataf= pd.DataFrame(funcionarios)
#Dataf

 # ex 002            //--//
 #Dataf.info()

 # ex 003          //--//

 #Dataf.value_counts("unidade")

  # ex 004          //--//

  #Dataf.value_counts("escala_noturna")

    # ex 005          //--//

#vendas_do_henrique = Dataf.iloc[7,"vendas"]
#print(vendas_do_henrique)

    # ex 006          //--//

    #for p in Dataf.vendas:
    #if p > 20000:
        #print(p)


        
            














