from flask import Flask, jsonify, request
from flask_cors import CORS
from Cards import Cards # Importa a tua classe exatamente como está

app = Flask(__name__)
CORS(app) # Permite que o teu HTML local fale com a API

# Variáveis globais para o estado do jogo (1 jogador)
money = 1000
bet = 0
pturn = 1
hturn = 1
estado="A jogar"

@app.route('/iniciar', methods=['POST'])
def iniciar():
    global money, bet, pturn, hturn, estado

    # Recebe a aposta que o HTML enviou
    data = request.get_json()
    bet = int(data.get('aposta', 10))

    #Reinicia variáveis
    pturn = 1
    hturn = 1
    money=money-bet
    Cards.ReDeck() # Reinicia o baralho
    Cards.HouseHand = [] # Limpa a mão da casa
    Cards.PlayerHand = [] # Limpa a mão do jogador
    estado="A jogar"
    
    # Dá as 2 cartas iniciais
    Cards.HouseHand.append(Cards.DrawCard())
    Cards.PlayerHand.append(Cards.DrawCard())
    Cards.PlayerHand.append(Cards.DrawCard())

    #Caso de BlackJack instantânio do jogador
    if pturn!=0:
        if Cards.PlayerScore() == 21 and pturn == 1:
            estado="Ganhou!"
            money=money+bet*3
            pturn=0
            hturn=0
    
    # Devolve a informação para o HTML desenhar no ecrã
    return jsonify({
        "dinheiro": money,
        "aposta": bet,
        "turno_casa": hturn,
        "turno_jogador": pturn,
        "cartas_jogador": Cards.PlayerLabel(),
        "pontuacao_jogador": Cards.PlayerScore(),
        "cartas_casa": Cards.HouseLabel(),
        "pontuacao_casa": Cards.HouseScore(),
        "estado": estado
    })

@app.route('/hit', methods=['GET'])
def hit():
    global money, bet, pturn, hturn, estado

    if Cards.PlayerScore() < 22 and pturn!=0:
        Cards.PlayerHand.append(Cards.DrawCard())
        pturn=pturn+1

        if Cards.PlayerScore()>21:
            estado="Perdeu"
            pturn=0
            hturn=0
        else:
            estado="A jogar"

        
    return jsonify({
        "cartas_jogador": Cards.PlayerLabel(),
        "pontuacao_jogador": Cards.PlayerScore(),
        "dinheiro": money,
        "estado": estado,
        "turno_jogador": pturn,
        "turno_casa": hturn
    })

@app.route('/hold', methods=['GET'])
def hold():
    global money, bet, hturn, pturn, estado

    pturn=0
    if hturn!=0:
        if Cards.HouseScore()==21 and hturn==1:
            estado="Perdeu!"
            pturn=0
            hturn=0

        if Cards.HouseScore()<17:
            Cards.HouseHand.append(Cards.DrawCard())
            hturn=hturn+1

        if Cards.HouseScore()<22 and Cards.HouseScore()>16:
            if Cards.HouseScore()<Cards.PlayerScore():
                money=money+bet*2
                estado = "Ganhou"
                hturn=0
            elif Cards.HouseScore()>Cards.PlayerScore():
                estado = "Perdeu"
                hturn=0
            else:
                estado = "Empate"
                money=money+bet
                hturn=0


        if Cards.HouseScore() > 21:
            estado = "Ganhou"
            money += bet*2
            hturn=0
        
    return jsonify({
        "cartas_casa": Cards.HouseLabel(),
        "pontuacao_casa": Cards.HouseScore(),
        "dinheiro": money,
        "estado": estado,
        "turno_casa": hturn,
        "turno_jogador": pturn
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True, port=8000)
