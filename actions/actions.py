from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet  # Importação essencial adicionada

class ActionFornecerSuporte(Action):

    def name(self) -> Text:
        return "action_fornecer_suporte"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        problema = tracker.get_slot("problema")

        acoes = self.obter_acoes(problema)

        if acoes and problema:
            solucoes_str = ", ".join(acoes)
            
            dispatcher.utter_message(template="utter_recomendar_solucao", 
                                     problema=problema, 
                                     acao=solucoes_str)
            
            return [SlotSet("problema", problema), SlotSet("acao", solucoes_str)]
        
        else:
            dispatcher.utter_message(text="Ainda estou aprendendo sobre esse problema específico. Posso te direcionar para um atendente humano?")
            return [SlotSet("problema", None), SlotSet("acao", None)]

    def obter_acoes(self, problema: Text) -> List[Text]:
        if not problema:
            return []
            
        solucoes_por_problema = {
            "conta": [
                "redefinir senha. Dica: https://suporte.com/senha", 
                "verificar e-mail de confirmação. Dica: https://suporte.com/confirmacao", 
                "limpar cache do navegador. Dica: https://suporte.com/cache"
            ],
            "bloqueada": [
                "entrar em contato com o financeiro. Suporte: https://suporte.com/financeiro", 
                "verificar termos de uso. Suporte: https://suporte.com/termos", 
                "aguardar 24h para desbloqueio. Suporte: https://suporte.com/status"
            ],
            "musica": [
                "verificar conexão de internet. Ajuda: https://suporte.com/conexao", 
                "atualizar o app. Ajuda: https://suporte.com/update", 
                "checar se o dispositivo de áudio está conectado. Ajuda: https://suporte.com/audio"
            ],
            "plano": [
                "acessar aba 'Assinatura'. Info: https://suporte.com/assinatura", 
                "verificar validade do cartão. Info: https://suporte.com/pagamentos", 
                "consultar tabela de preços. Info: https://suporte.com/precos"
            ],
            "abre": [
                "reinstalar o aplicativo. Técnico: https://suporte.com/reinstalar", 
                "verificar atualizações do sistema. Técnico: https://suporte.com/sistema", 
                "reiniciar o aparelho. Técnico: https://suporte.com/reset"
            ],
            "nova": [
                "clicar em 'Cadastre-se'. Registro: https://suporte.com/cadastro", 
                "usar uma conta Google/Facebook. Registro: https://suporte.com/social", 
                "confirmar identidade via SMS. Registro: https://suporte.com/sms"
            ]
        }

        return solucoes_por_problema.get(problema.lower(), [])