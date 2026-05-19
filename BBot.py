from iris import ChatContext
from discord import *

def xr_link(chat: ChatContext, kl):
    match chat.message.command:
        case "!출석":
            send_kaka0_link(chat, kl)
        case "!출첵":
            send_kakao_link(chat, kl)
