import telebot
import time
import random
import os

# =========== ÁREA DE CONFIGURAÇÃO (FINAL E CORRETA) ===========
TOKEN = "8272120672:AAFPTNTVl7JveC-C-52BCbLK_-wF0iIdKKI" # Token do @Isabellegerentebot
CHAT_ID = "-1002765666559" # ID do grupo "Isabelle - prévias🫦"
INTERVALO_ENTRE_POSTS_EM_MINUTOS = 60 # RITMO NORMAL: 1 POST POR HORA

# =========== ARSENAL DE POSTS ===========
# A lista de file_ids que garimpamos.
posts = [
    # Post 1
    {"legenda": "O vídeo que meu ex me proibiu de postar.\nAzar o dele, sorte a sua.\nClica embaixo. 👇", "midia": "AgACAgEAAxkBAAMEaLuJ0X2R3OlOWaCEuVVdCa8TVBoAAk-vMRt6SeFFKtBQ9oGme14BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 2
    {"legenda": "Isso aqui é ilegal em 3 países.\nClica pra descobrir o motivo. 😏👇", "midia": "AgACAgEAAxkBAAMFaLuJ0YrYdGDmQJKGTnby437Lr2UAAj2vMRsawdlFHCu1BrA1W08BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 3
    {"legenda": "Aposto que você não dura 30 segundos assistindo o resto.\nMe prova o contrário. 🔥", "midia": "AgACAgEAAxkBAAMGaLuJ0Y6dFFtXP34R8AzwgL1adLIAAjyvMRsawdlFdgpal4cDhU4BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 4
    {"legenda": "Imagina que essa foto tem som. \nO áudio completo tá te esperando no VIP. \n🤫👇", "midia": "AgACAgEAAxkBAAMHaLuJ0YyRTUa-dZ7ksRLuY6mgnFUAAj6vMRsawdlFRX3_tiyF4foBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 5
    {"legenda": "98% dos caras não têm coragem de ver o final desse vídeo. \nE você? Clica aí. 👇", "midia": "AgACAgEAAxkBAAMIaLuJ0T126NXnawb179Ky5pRdGiMAAj-vMRsawdlFS0P7GUQJ1dgBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 6
    {"legenda": "Sem filtro, sem roteiro, só eu e a câmera. \nO resultado completo tá no botão. 😈", "midia": "AgACAgEAAxkBAAMJaLuJ0fzvqx4W6vuOlEFR8f7UZUwAAkGvMRsawdlFtev6-esyBvkBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 7
    {"legenda": "Um gostinho do que acontece quando eu acho que ninguém tá olhando... \nO resto é proibido. 👇", "midia": "AgACAgEAAxkBAAMKaLuJ0U99biOszrFiLmMbXrOEB5UAAkCvMRsawdlFsT_3Xa2bg0IBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 8
    {"legenda": "Isso é um convite. \nOnde a gente vai terminar a noite depende do seu clique. \n🔥👇", "midia": "AgACAgEAAxkBAAMLaLuJ0TvuUMwfqWqW8f75YPhBXFEAAkKvMRsawdlF2LdKXfDWiQMBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 9
    {"legenda": "Me pediram pra não postar isso. \nTarde demais. \nClica antes que eu me arrependa. 💣", "midia": "AgACAgEAAxkBAAMMaLuJ0SzHn_TwSeC3I-GtYTp9nfcAAkOvMRsawdlF4chCA2HWsGQBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 10
    {"legenda": "Se essa foto te incomodou, nem sonhe em clicar no botão. \n🔞👇", "midia": "AgACAgEAAxkBAAMNaLuJ0Wzo-FT-JvuiaVFLIp6_d10AAkSvMRsawdlFS63IvamoVjMBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 11
    {"legenda": "Minha DM lotou depois que postei isso nos stories por 5 minutos. \nAgora tá aqui pra sempre. \n👇", "midia": "AgACAgEAAxkBAAMOaLuJ1A24hC8RAeX-iizcDz88Cw0AAkWvMRsawdlFI7yelic0Dp4BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 12
    {"legenda": "O que acontece nos bastidores, geralmente fica nos bastidores. \nHoje não. 🔥", "midia": "AgACAgEAAxkBAAMPaLuJ1Ca_rGZFGFgI4yVXlKHgfK4AAkavMRsawdlFq30VGKdtkjcBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 13
    {"legenda": "Tô te esperando no VIP pra gente terminar o que essa foto começou. \n😏👇", "midia": "AgACAgEAAxkBAAMQaLuJ1Ke-RVdozc3TgL_t2bVWtacAAkevMRsawdlFcbnDqESNgmMBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 14
    {"legenda": "Alerta: o conteúdo no botão abaixo vicia. \nNão diga que não avisei. \n😈👇", "midia": "AgACAgEAAxkBAAMRaLuJ1ORDwPRJdNzNe-F-DwaGyQ8AAkivMRsawdlFmytDv3pZi8gBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 15
    {"legenda": "A diferença entre a prévia e o vídeo completo é a mesma entre um beijo e uma foda. \nClica pra entender. 💦", "midia": "AgACAgEAAxkBAAMSaLuJ1A4j8E9hHmQhijx_X2jZY7kAAkmvMRsawdlFXLF3aeeoQrsBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 16
    {"legenda": "Mandei isso pro cara errado sem querer. \nAgora vou mandar pra pessoa certa: você. \n👇", "midia": "AgACAgEAAxkBAAMTaLuJ1DMCH1GVa1yiz4TC1hT7W5sAAkqvMRsawdlFbemoajbA1oQBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 17
    {"legenda": "A definição de 'proibido para menores'. \nSe você for maior, o botão é todo seu. \n🔞👇", "midia": "AgACAgEAAxkBAAMUaLuJ1Cf7kc50sn4yhB8RH9GywSAAAkuvMRsawdlFgxNBnNlhNcoBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 18
    {"legenda": "Tem coisas que eu só faço pra quem paga. \nIsso é uma delas. 🔥", "midia": "AgACAgEAAxkBAAMVaLuJ1Kjq_va7rVjlLCBekaJoqNIAAkyvMRsawdlFUwUY3I9HRUsBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 19
    {"legenda": "Um segredo entre eu, você e quem mais tiver coragem de clicar. \n🤫👇", "midia": "AgACAgEAAxkBAAMWaLuJ1FRyXCiqmX1w_vyq-gqoPbEAAk2vMRsawdlFBj22u9O8qHABAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 20
    {"legenda": "Pensa no seu desejo mais sujo. \nProvavelmente tá no vídeo que esse botão abre. 😈👇", "midia": "AgACAgEAAxkBAAMXaLuJ1AKnWNB_9our_s_RkuGs_IMAAk6vMRsawdlFVKnSbifYA84BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 21
    {"legenda": "Eu ia descrever o que acontece, \nmas é melhor você ver com os próprios olhos. 💦", "midia": "AgACAgEAAxkBAAMZaLuJ1UEqNY6q4PsS-8H950_9DocAAlGvMRsawdlF4PtFP9wcBykBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 22
    {"legenda": "Isso não é um teste. \nÉ uma armadilha de gemidos. \nClica por sua conta e risco. 💣👇", "midia": "AgACAgEAAxkBAAMaaLuJ1R6c3cqhQFlV_rOLlEA3UqQAAlCvMRsawdlFHWzXrw-to5IBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 23
    {"legenda": "A versão sem censura que nenhuma plataforma deixaria no ar. \nSó no meu VIP. 👇", "midia": "AgACAgEAAxkBAAMbaLuJ1WVkhTHv8LSiQF46uiNM91UAAlKvMRsawdlFvFxQKbyhK18BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 24
    {"legenda": "Se você acha que já viu de tudo, clica no botão e repense suas certezas. \n🔥", "midia": "AgACAgEAAyEFAASo7DjxAANwaLkBFPLLCRqOcOcFvv5-l1DHEwAD_q0xG-AHyUUB-6YHKeQeTgEAAwIAA3kAAzYE"}, # Adicionei o file_id do primeiro post aqui para completar 24
]

# Daqui pra baixo, o motor da máquina.
# ---------------------------------------------------------------------
bot = telebot.TeleBot(TOKEN)

print(">>> BOT DE PRODUÇÃO INICIADO. Operação 100% interna e à prova de falhas. <<<")

while True:
    try:
        post_aleatorio = random.choice(posts)
        markup = telebot.types.InlineKeyboardMarkup()
        btn = telebot.types.InlineKeyboardButton(text=post_aleatorio["texto_botao"], url=post_aleatorio["link_botao"])
        markup.add(btn)
        
        bot.send_photo(CHAT_ID, photo=post_aleatorio['midia'], caption=post_aleatorio['legenda'], reply_markup=markup)
        print(f"Post enviado: {post_aleatorio['legenda']}")
        
        print(f"Próximo post em {INTERVALO_ENTRE_POSTS_EM_MINUTOS} minutos...")
        time.sleep(INTERVALO_ENTRE_POSTS_EM_MINUTOS * 60)
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}. Verificando o file_id: {post_aleatorio.get('midia', 'N/A')}")
        time.sleep(30)