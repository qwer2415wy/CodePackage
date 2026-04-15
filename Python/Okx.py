import telebot
from flask import Flask,request,abort
from okx import Trade,Account,PublicData
import time
import threading

TG_bot = telebot.TeleBot('Your_Telegram_Bot_Token_Here')
TG_chat_ID = 'Your_Telegram_Chat_ID_Here'

passphrase = "Your_OKX_Passphrase_Here"

flag = "0"

#USDT下單程序
def USDT_place_trade(name, basebal, ordervol, key, secret, Coin, Price, T_Side):
    tradeAPI = Trade.TradeAPI(key, secret, passphrase, False, flag, debug=False)
    accountAPI = Account.AccountAPI(key, secret, passphrase, False, flag, debug=False)
    publicDataAPI = PublicData.PublicAPI(flag=flag, debug=False)
    
    if float(accountAPI.get_account_balance(ccy="USDT")['data'][0]['details'][0]['availBal']) >= basebal:
        if T_Side == "long":
            accountAPI.set_leverage(instId=Coin,lever="10",mgnMode="isolated",posSide="long")  #設置槓桿

            result = tradeAPI.place_order(
                instId=Coin,
                tdMode="isolated",
                side="buy",
                posSide="long",
                ordType="market",
                sz=str(publicDataAPI.get_convert_contract_coin(instId=Coin, sz=str(round((10/Price)*ordervol, 3)))['data'][0]['sz']),
                tpTriggerPx=str(round(Price+(Price*0.01), 3)),
                tpOrdPx="-1",
                slTriggerPx=str(round(Price-(Price*0.0115), 3)),
                slOrdPx="-1"
            )
            if result["code"] == "0":
                print("[!]成功下單，訂單ID = ",result["data"][0]["ordId"])
            else:
                print("[X]發生錯誤問題，錯誤碼 = ",result["data"][0]["sCode"], ", 錯誤訊息 = ", result["data"][0]["sMsg"])

        elif T_Side == "short":
            accountAPI.set_leverage(instId=Coin,lever="10",mgnMode="isolated",posSide="short")  #設置槓桿

            result = tradeAPI.place_order(
                instId=Coin,
                tdMode="isolated",
                side="sell",
                posSide="short",
                ordType="market",
                sz=str(publicDataAPI.get_convert_contract_coin(instId=Coin, sz=str(round((10/Price)*ordervol, 3)))['data'][0]['sz']),
                tpTriggerPx=str(round(Price-(Price*0.01), 3)),
                tpOrdPx="-1",
                slTriggerPx=str(round(Price+(Price*0.0115), 3)),
                slOrdPx="-1"
            )
            if result["code"] == "0":
                print("[!]成功下單，訂單ID = ",result["data"][0]["ordId"])
            else:
                print("[X]發生錯誤問題，錯誤碼 = ",result["data"][0]["sCode"], ", 錯誤訊息 = ", result["data"][0]["sMsg"])
        
        else:
            print("未填入T_Side參數")

    else:
        TG_bot.send_message( 1645997380, "帳戶: " + name + " _餘額低於規定!\n餘額: " + str(round(float(accountAPI.get_account_balance(ccy="USDT")['data'][0]['details'][0]['availBal']), 2)) + "USDT")

#USDC下單程序
def USDC_place_trade(name, basebal, ordervol, key, secret, Coin, Price, T_Side):
    tradeAPI = Trade.TradeAPI(key, secret, passphrase, False, flag, debug=False)
    accountAPI = Account.AccountAPI(key, secret, passphrase, False, flag, debug=False)
    publicDataAPI = PublicData.PublicAPI(flag=flag, debug=False)
    
    if float(accountAPI.get_account_balance(ccy="USDC")['data'][0]['details'][0]['availBal']) >= basebal:
        if T_Side == "long":
            accountAPI.set_leverage(instId=Coin,lever="10",mgnMode="isolated",posSide="long")  #設置槓桿

            result = tradeAPI.place_order(
                instId=Coin,
                tdMode="isolated",
                side="buy",
                posSide="long",
                ordType="optimal_limit_ioc",
                sz=str(publicDataAPI.get_convert_contract_coin(instId=Coin, sz=str(round((10/Price)*ordervol, 3)))['data'][0]['sz']),
                tpTriggerPx=str(round(Price+(Price*0.0098), 3)),
                tpOrdPx="-1",
                slTriggerPx=str(round(Price-(Price*0.0115), 3)),
                slOrdPx="-1"
            )
            if result["code"] == "0":
                print("[!]成功下單，訂單ID = ",result["data"][0]["ordId"])
                print("------------------------------------------------")
            else:
                TG_bot.send_message( 1645997380, "[X]發生錯誤問題，錯誤碼 = " + result["data"][0]["sCode"] + ", 錯誤訊息 = " + result["data"][0]["sMsg"])

        elif T_Side == "short":
            accountAPI.set_leverage(instId=Coin,lever="10",mgnMode="isolated",posSide="short")  #設置槓桿

            result = tradeAPI.place_order(
                instId=Coin,
                tdMode="isolated",
                side="sell",
                posSide="short",
                ordType="optimal_limit_ioc",
                sz=str(publicDataAPI.get_convert_contract_coin(instId=Coin, sz=str(round((10/Price)*ordervol, 3)))['data'][0]['sz']),
                tpTriggerPx=str(round(Price-(Price*0.0098), 3)),
                tpOrdPx="-1",
                slTriggerPx=str(round(Price+(Price*0.0115), 3)),
                slOrdPx="-1"
            )
            if result["code"] == "0":
                print("[!]成功下單，訂單ID = ",result["data"][0]["ordId"])
                print("------------------------------------------------")
            else:
                TG_bot.send_message( 1645997380, "[X]發生錯誤問題，錯誤碼 = ",result["data"][0]["sCode"], ", 錯誤訊息 = ", result["data"][0]["sMsg"])
        
        else:
            TG_bot.send_message( 1645997380, "未填入T_Side參數")

    else:
        TG_bot.send_message( 1645997380, "帳戶: " + name + " _餘額低於規定!\n餘額: " + str(round(float(accountAPI.get_account_balance(ccy="USDC")['data'][0]['details'][0]['availBal']), 2)) + "USDC")

def Final_Close(key, secret, Coin, T_Side):
    accountAPI = Account.AccountAPI(key, secret, passphrase, False, flag, debug=False)
    pos = accountAPI.get_positions(instType="SWAP", instId=Coin)

    time.sleep(2)
    for check in pos["data"]:
        if check["availPos"] != '':
            TG_bot.send_message( 1645997380, "[!]查詢到持倉尚未關閉，啟動關閉程序！")
            tradeAPI.close_positions(instId=Coin, mgnMode="isolated", posSide=T_Side)

app = Flask(__name__)

@app.route("/sunokx",methods=["POST"])
def sunokx():
    if request.method == 'POST':
        Price = float(request.json['Price'])
        Coin = request.json['Coin']
        if (request.json['L/S'] == 'L') & (request.json['O/C'] == 'O'): #開多
            ##########################################         單筆保證金=總資產x40%，開單標準=單筆保證金+(單筆保證金x12%)         ##########################################
            L_Sun = threading.Thread(target=USDC_place_trade, args= ("Sun", 4800, 4300, "XXX", "XXX", Coin, Price, "long")).start()

            TG_bot.send_message( 1645997380, "_OKX\n" + "幣種: " + request.json['Coin'] + "\n狀態: 做多" + "\n入場價格: " + str(Price) + "\n止盈價格: " + str(round(Price+(Price*0.0098), 3)) + "\n止損價格: " + str(round(Price-(Price*0.0115), 3)))
            return 'Success', 200


        elif (request.json['L/S'] == 'S') & (request.json['O/C'] == 'O'): #開空
            ##########################################         單筆保證金=總資產x40%，開單標準=單筆保證金+(單筆保證金x12%)         ##########################################
            S_Sun = threading.Thread(target=USDC_place_trade, args= ("Sun", 4800, 4300, "XXX", "XXX", Coin, Price, "short")).start()

            TG_bot.send_message( 1645997380, "_OKX\n" + "幣種: " + request.json['Coin'] + "\n狀態: 做空"+ "\n入場價格: " + str(Price) + "\n止盈價格: " + str(round(Price-(Price*0.0098), 3)) + "\n止損價格: " + str(round(Price+(Price*0.0115), 3)))
            return 'Success', 200


        elif (request.json['L/S'] == 'L') & (request.json['O/C'] == 'C'): #平多
            TG_bot.send_message( 1645997380, "_OKX\n" + "幣種: " + request.json['Coin'] + "\n狀態: 平多 | 指標觸發")

            return 'Success', 200
        elif (request.json['L/S'] == 'S') & (request.json['O/C'] == 'C'): #平空
            TG_bot.send_message( 1645997380, "_OKX\n" + "幣種: " + request.json['Coin'] + "\n狀態: 平空 | 指標觸發")

            return 'Success', 200
    else:
        abort(400)

##總指令
def Strategy():
    app.run(port="8889")
if __name__ == '__main__':
    Strategy()