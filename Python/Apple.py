from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext
import requests
from bs4 import BeautifulSoup
from requests.utils import quote
import re

# Token 已設置
TOKEN = 'Your_Telegram_Bot_Token_Here'

async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('請發送 Apple Store 分享連結。')

async def handle_message(update: Update, context: CallbackContext) -> None:
    text = update.message.text
    if 'apps.apple.com' in text:
        app_info = get_app_info(text)
        if 'error' in app_info:
            await update.message.reply_text(f"發生錯誤: {app_info['error']}")
        else:
            response = format_app_info(app_info)
            await update.message.reply_text(response)
    else:
        await update.message.reply_text('請發送有效的 Apple Store 分享連結。')

def get_app_info(link: str) -> dict:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        # 使用正則表達式提取 id 和數字
        match = re.search(r'/id(\d+)', link)
        if match:
            app_id = match.group(1)
            # 構建新的網址
            new_link = f"https://apps.apple.com/ng/app/id{app_id}"
            encoded_link = quote(new_link, safe=':/')
            response = requests.get(encoded_link, headers=headers)
            response.encoding = 'utf-8'  # 確保使用 UTF-8 編碼
            soup = BeautifulSoup(response.text, 'html.parser')
            
            app_name = soup.find('h1', {'class': 'product-header__title'}).text.strip()
            
            iap_section = soup.find_all('li', {'class': 'list-with-numbers__item'})
            if iap_section:
                iap_info = []
                seen_items = set()
                for item in iap_section:
                    name = item.find('span', {'class': 'list-with-numbers__item__title'}).text.strip()
                    price = item.find('span', {'class': 'list-with-numbers__item__price'}).text.strip()
                    price = price.replace('â¦Â', '₦')  # 替換亂碼為 ₦
                    if (name, price) not in seen_items:
                        seen_items.add((name, price))
                        iap_info.append(f'{name} - {price}')
                
                return {
                    'name': app_name,
                    'iap': '\n'.join(iap_info)
                }
            else:
                return {
                    'name': app_name,
                    'iap': 'No in-app purchases found'
                }
        else:
            return {'error': '無法提取應用 ID'}
    except Exception as e:
        return {'error': str(e)}

def format_app_info(app_info: dict) -> str:
    response = f"應用名稱: {app_info['name']}\n\n"
    
    if app_info['iap']:
        response += "應用內購買項目:\n"
        response += app_info['iap']
    else:
        response += "此應用沒有應用內購買項目或無法獲取相關信息。"
    
    return response

def main() -> None:
    application = Application.builder().token(TOKEN).build()

    # 添加處理程序
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # 啟動機器人
    print("機器人已啟動...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()