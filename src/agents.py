# ===========================================
#  AGENTES DEL PROYECTO MULTI-AGENTE
#  Investigador | Redactor | Revisor
# ===========================================

from langchain_community.tools import DuckDuckGoSearchRun
from huggingface_hub import InferenceClient

# ===========================================
# 1. AGENTE INVESTIGADOR
# ===========================================

class Investigador:
    def __init__(self, tema):
        self.tema = tema
        self.search_tool = DuckDuckGoSearchRun()

    def buscar_fuentes(self):
        query = (
            f"{self.tema} site:researchgate.net OR site:medium.com OR site:arxiv.org"
        )
        try:
            resultados = self.search_tool.run(query)
            return resultados
        except Exception as e:
            return f"Error en búsqueda: {e}"


# ===========================================
# 2. AGENTE REDACTOR (usa HuggingFace API)
# ===========================================

class Redactor:
    def __init__(self):
        self.modelo = "facebook/bart-large-cnn"
        self.client = InferenceClient(token=self._leer_token())

    def _leer_token(self):
        try:
            with open(".env", "r") as f:
                linea = f.read().strip()
                return linea.split("=")[1].strip()
        except:
            return None

    def generar_resumen(self, texto):
        try:
            result = self.client.summarization(
                model=self.modelo,
                text=texto
            )

            if isinstance(result, dict) and "summary_text" in result:
                return result["summary_text"]

            if hasattr(result, "summary_text"):
                return result.summary_text

            return str(result)

        except Exception as e:
            return f"Error en generación de resumen: {e}"


# ===========================================
# 3. AGENTE REVISOR (Simulado, estilo LAB JSON)
# ===========================================

class Revisor:
    def __init__(self):
        pass

    def evaluar_texto(self, texto):
        evaluacion = (
            "El texto presenta una estructura clara y mantiene coherencia general. "
            "Sin embargo, podría reforzarse el tono académico utilizando transiciones más formales. "
            "Además, sería útil incluir ejemplos concretos que conecten las aplicaciones mencionadas "
            "con los desafíos éticos descritos. "
            "Mejora sugerida: Añadir una oración que explique explícitamente cómo los usos prácticos "
            "de los LLM se relacionan con los riesgos éticos discutidos."
        )
        return evaluacion
