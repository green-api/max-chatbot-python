from max_chatbot_python import GreenAPIBot, Notification

bot = GreenAPIBot(
    "1101100407", "c84b187e97364f7d881771b87af91d526e0f68060c2b43f9be"
)

SUPPORT_NUMBERS = [
    "79003648595@c.us", "79166444433@c.us", "79854347895@c.us",
    "79099092648@c.us", "79104313937@c.us", "79286048840@c.us", 
    "79772886316@c.us", "79919720375@c.us", "79773703401@c.us", 
    "79917277382@c.us", "79959191204@c.us", "79930858840@c.us", 
    "79031472812@c.us", "79853533280@c.us"]

@bot.router.outgoing_message()
def message_handler2(notification: Notification) -> None:
        message = notification.message_text
        chat_id = notification.get_chat()
        print("кукареку", message)
        if chat_id.endswith("@g.us"):
            try:
                print("отправил", chat_id)
                name_chat = bot.api.groups.getGroupData(chat_id).data['subject']
                handle_support_response(chat_id, name_chat)
            except Exception as e:
                logger.error(f"Ошибка обработки сообщения: {str(e)}", exc_info=True)



@bot.router.message()
def message_handler(notification: Notification) -> None:
    try:
        chat_id = notification.get_chat()
        if chat_id.endswith("@g.us"):
            name_chat = bot.api.groups.getGroupData(chat_id).data['subject']
            print(notification.sender)
            sender = notification.sender
            print(sender)
            # Обработка сообщений от клиентов
            message_type = notification.api.journals.getMessage(
                    chatId=chat_id, idMessage=notification.get_id_message()).data['typeMessage']
            if message_type != 'reactionMessage':
                    
                # Обработка сообщений от поддержки
                if sender in SUPPORT_NUMBERS:
                    logger.info(f"Сообщение от поддержки: {sender}")
                    handle_support_response(chat_id, name_chat)
                    return
                else:
                    print("Активные таймеры до сброса")
                    #reset_timers(chat_id, name_chat)
                # if message_type != 'reactionMessage' and sender not in SUPPORT_NUMBERS:
                #     logger.info(f"Активные таймеры до сброса: {active_timers[chat_id]}")
                #     reset_timers(chat_id, name_chat)
            else:
               print("1")
        else:
            print("12321")
            
    except Exception as e:
        print("error")
        #logger.error(f"Ошибка обработки сообщения: {str(e)}", exc_info=True)

bot.run_forever()
