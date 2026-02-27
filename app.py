from flask import Flask, render_template, redirect, flash, request
import requests

app =Flask(__name__)

ENDPOINT = "https://dragonball-api.com/api/characters?affiliation=Z%20fighter"
app.secret_key = "senha_ultra_secreta"


def listar_personagens():
    answer = requests.get(ENDPOINT)#Consulta
    if answer.status_code ==200:
        personagens = answer.json()
        return personagens
    else:
        flash("Erro, Guerreiros Z em descanso")
        return None
    

#Rota Principal

@app.route('/', methods= ["GET"])
def index():
    personagens = listar_personagens()
    return render_template('index.html',
                           personagens = personagens)

#Rota para os personagens
@app.route('/personagem', methods = ["GET","POST"])
def personagem():
    if request.method == "GET":
        return redirect('/')
    elif request.method == "POST":
        personagem = request.form.get('personagem')
        
        answer = requests.get(f'https://dragonball-api.com/api/characters/{personagem}')#Consulta
        if answer.status_code ==200:
            personagem = answer.json()
            nome = personagem['name']
            ki = personagem['ki']
            tranformacoes = personagem['transformations']
            imagem = personagem['image']
            raca = personagem['race']
            return  render_template('guerreiro.html',
                                    sucesso = True,
                                    nome = nome,
                                    ki = ki,
                                    tranformacoes = tranformacoes,
                                    imagem = imagem,
                                    raca = raca)
            
        else:
            flash("Erro, Guerreiros Z em descanso")
            return redirect('/') 
    
    
    
    
    
    
@app.errorhandler(404)
def page_not_founded(erro):
    return render_template('erro404.html')
    
#ERRO 500
@app.errorhandler(500)
def page_not_founded(erro):
    return render_template('erro500.html')
    
    
if __name__ == "__main__":
    app.run(debug=True)
    
    

