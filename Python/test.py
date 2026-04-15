import telebot
from okx import Trade,Account,PublicData
import time

TG_bot = telebot.TeleBot('Your_Telegram_Bot_Token_Here')
TG_chat_ID = 'Your_Telegram_Chat_ID_Here'

passphrase = "Your_OKX_Passphrase_Here"

flag = "1"  # 實盤: 0, 模擬: 1

key = ""
secret = ""

tradeAPI = Trade.TradeAPI(key, secret, passphrase, False, flag, debug=False)
accountAPI = Account.AccountAPI(key, secret, passphrase, False, flag, debug=False)
publicDataAPI = PublicData.PublicAPI(flag=flag, debug=False)

pos = accountAPI.get_positions(instType="SWAP", instId="BTC-USDC-SWAP")

for i in pos["data"]:
    if i["availPos"] != '':
        print("Hold Pos, Auto close it now!")
        print(tradeAPI.close_positions(instId="BTC-USDC-SWAP", mgnMode="isolated", posSide="long"))
