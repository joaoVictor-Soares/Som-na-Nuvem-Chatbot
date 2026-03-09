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
            "conta": ["redefinir senha", "verificar e-mail de confirmação", "limpar cache do navegador"],
            "bloqueada": ["entrar em contato com o financeiro", "verificar termos de uso", "aguardar 24h para desbloqueio"],
            "musica": ["verificar conexão de internet", "atualizar o app", "checar se o dispositivo de áudio está conectado"],
            "plano": ["acessar aba 'Assinatura'", "verificar validade do cartão", "consultar tabela de preços"],
            "abre": ["reinstalar o aplicativo", "verificar atualizações do sistema", "reiniciar o aparelho"],
            "nova": ["clicar em 'Cadastre-se'", "usar uma conta Google/Facebook", "confirmar identidade via SMS"]
        }

        return solucoes_por_problema.get(problema.lower(), [])