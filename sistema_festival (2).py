from abc import ABC, abstractmethod
import uuid
from datetime import date

# -------------------------------------------------
# 1) Interface                                    🡇
# -------------------------------------------------
class Logavel(ABC):
    """Qualquer classe logável DEVE implementar logar_entrada()."""
    @abstractmethod
    def logar_entrada(self):
        pass

# -------------------------------------------------
# 2) Mixins                                       🡇
# -------------------------------------------------
class IdentificavelMixin:
    """Gera um ID único; combine-o com outras classes."""
    def __init__(self):
        # gerar e armazenar um ID usando uuid.uuid4()
        self._id = str(uuid.uuid4())
    def get_id(self):
        # retornar o ID
        return self._id

class AuditavelMixin:
    """Fornece logs simples ao console."""
    def log_evento(self, evento: str):
        # imprimir no formato  [LOG] <evento>
        print(f"[LOG] {evento}")

# -------------------------------------------------
# 3) Classe base Pessoa                           🡇
# -------------------------------------------------
class Pessoa:
    """Classe base para pessoas do sistema."""
    def __init__(self, nome: str, cpf: str):
        # armazenar nome e cpf como atributos protegidos
        self._nome = nome
        self._cpf = cpf
    @property
    def nome(self):
        # retornar o nome
        return self._nome
    def __str__(self):
        # "Maria (123.456.789-00)"
        return f"{self._nome} ({self._cpf})"

# -------------------------------------------------
# 4) Ingresso — classe simples                    🡇
# -------------------------------------------------
class Ingresso:
    def __init__(self, codigo: str, tipo: str, preco: float):
        self.codigo = codigo
        self.tipo = tipo  # ex.: 'Pista', 'VIP', 'Backstage'
        self.preco = preco
    def __str__(self):
        return f"[{self.codigo}] {self.tipo} – R$ {self.preco:.2f}"

# -------------------------------------------------
# 5) Cliente                                      🡇
# -------------------------------------------------
class Cliente(Pessoa):
    """Herda de Pessoa e possui ingressos."""
    def __init__(self, nome: str, cpf: str, email: str):
        # chamar super().__init__ e criar lista vazia de ingressos
        super().__init__(nome, cpf)
        self.email = email
        self.ingressos = []
    def comprar_ingresso(self, ingresso: Ingresso):
        # adicionar ingresso à lista
        self.ingressos.append(ingresso)
    def listar_ingressos(self):
        # imprimir os ingressos
        if not self.ingressos:
            print(f"{self.nome} não possui ingressos.")
            return
        print(f"Ingressos de {self.nome}:")
        for ing in self.ingressos:
            print("  ", ing)

# -------------------------------------------------
# 6) Funcionario (herança múltipla + mixins)      🡇
# -------------------------------------------------
class Funcionario(Pessoa, IdentificavelMixin, AuditavelMixin, Logavel):
    """
    Herda de Pessoa, IdentificavelMixin e implementa Logavel.
    Também usa AuditavelMixin para logs.
    """
    def __init__(self, nome: str, cpf: str, cargo: str, registro: str):
        # inicializar Pessoa e IdentificavelMixin
        Pessoa.__init__(self, nome, cpf)
        IdentificavelMixin.__init__(self)
        self.cargo = cargo
        self.registro = registro
    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Cargo: {self.cargo}")
        print(f"Registro: {self.registro}")
        print(f"ID: {self.get_id()}")
    def logar_entrada(self):
        # registra no log usando AuditavelMixin.log_evento
        self.log_evento(f"Funcionário {self.nome} (registro {self.registro}) logou entrada.")

# -------------------------------------------------
# 7) Palco (objeto de composição)                 🡇
# -------------------------------------------------
class Palco:
    """Objeto que compõe o Festival."""
    def __init__(self, nome: str, capacidade: int):
        # armazenar nome e capacidade
        self.nome = nome
        self.capacidade = int(capacidade)
    def resumo(self):
        # retornar string "Palco X – cap. Y pessoas"
        return f"Palco {self.nome} – cap. {self.capacidade} pessoas"
    def __str__(self):
        return self.resumo()

# -------------------------------------------------
# 8) Festival (composição com Palco)              🡇
# -------------------------------------------------
class Festival:
    """
    Atributos: nome, data, local, palco
    Listas: clientes, equipe, ingressos
    """
    def __init__(self, nome: str, data: date, local: str, palco: Palco):
        self.nome = nome
        self.data = data
        self.local = local
        self.palco = palco
        self.clientes = []   # lista de objetos Cliente
        self.equipe = []     # lista de Funcionarios
        self.ingressos = []  # lista de Ingresso vendidos
    def vender_ingresso(self, cliente: Cliente, ingresso: Ingresso):
        """
        Checar duplicidade & capacidade.
        - Não vender se já existe ingresso com mesmo código no festival.
        - Não vender se capacidade já foi atingida.
        """
        # duplicidade por código
        if any(ing.codigo == ingresso.codigo for ing in self.ingressos):
            print(f"ERRO: Ingresso com código {ingresso.codigo} já foi vendido para este festival.")
            return False
        # capacidade (nº ingressos vendidos < capacidade)
        if len(self.ingressos) >= self.palco.capacidade:
            print(f"ERRO: Capacidade do palco '{self.palco.nome}' atingida. Não é possível vender mais ingressos.")
            return False
        # vender: adicionar ao festival e ao cliente
        self.ingressos.append(ingresso)
        cliente.comprar_ingresso(ingresso)
        # registrar cliente na lista se ainda não estiver
        if cliente not in self.clientes:
            self.clientes.append(cliente)
        print(f"VENDIDO: {ingresso} para {cliente.nome} no festival '{self.nome}'.")
        return True
    def adicionar_funcionario(self, func: Funcionario):
        if func not in self.equipe:
            self.equipe.append(func)
            print(f"Funcionário '{func.nome}' adicionado à equipe do festival '{self.nome}'.")
    def listar_clientes(self):
        if not self.clientes:
            print(f"Nenhum cliente no festival '{self.nome}'.")
            return
        print(f"Clientes do festival '{self.nome}':")
        for c in self.clientes:
            print(f"  - {c}")
    def listar_equipe(self):
        if not self.equipe:
            print(f"Nenhuma equipe no festival '{self.nome}'.")
            return
        print(f"Equipe do festival '{self.nome}':")
        for f in self.equipe:
            print(f"  - {f.nome} | cargo: {f.cargo} | id: {f.get_id()}")
    def listar_ingressos(self):
        if not self.ingressos:
            print(f"Nenhum ingresso vendido para '{self.nome}'.")
            return
        print(f"Ingressos vendidos para '{self.nome}':")
        for ing in self.ingressos:
            print(f"  - {ing}")

# -------------------------------------------------
# 9) EmpresaEventos                               🡇
# -------------------------------------------------
class EmpresaEventos:
    """Agrupa seus festivais (has-a)."""
    def __init__(self, nome: str):
        # validar nome (≥ 3 letras) e criar lista vazia de festivais
        if not isinstance(nome, str) or len(nome.strip()) < 3:
            raise ValueError("Nome da empresa deve ter ao menos 3 caracteres.")
        self._nome = nome.strip()
        self.festivais = []
    @property
    def nome(self):
        # retornar nome
        return self._nome
    @nome.setter
    def nome(self, novo_nome: str):
        # validar + atualizar nome
        if not isinstance(novo_nome, str) or len(novo_nome.strip()) < 3:
            raise ValueError("Nome da empresa deve ter ao menos 3 caracteres.")
        self._nome = novo_nome.strip()
    def adicionar_festival(self, festival: Festival):
        # adicionar festival à lista
        if festival not in self.festivais:
            self.festivais.append(festival)
            print(f"Festival '{festival.nome}' adicionado à empresa '{self._nome}'.")
    def buscar_festival(self, nome: str):
        # retornar festival ou None (busca case-insensitive)
        nome_lower = nome.strip().lower()
        for f in self.festivais:
            if f.nome.strip().lower() == nome_lower:
                return f
        return None
    def listar_festivais(self):
        # imprimir todos os festivais
        if not self.festivais:
            print(f"A empresa '{self._nome}' não possui festivais cadastrados.")
            return
        print(f"Festivais da empresa '{self._nome}':")
        for f in self.festivais:
            print(f"  - {f.nome} ({f.data.isoformat()}) — {f.palco.resumo()}")

# -------------------------------------------------
# 10) Auditor (Identificável + Logável)           🡇
# -------------------------------------------------
class Auditor(IdentificavelMixin, Logavel):
    """
    Herda de IdentificavelMixin e implementa Logavel.
    A auditoria verifica:
      - Nº de ingressos vendidos <= capacidade do palco
      - existe ao menos 1 funcionário
    """
    def __init__(self, nome: str):
        IdentificavelMixin.__init__(self)
        self.nome = nome
    def logar_entrada(self):
        # registra entrada no sistema
        print(f"[AUDIT] Auditor {self.nome} (ID: {self.get_id()}) logou entrada.")
    def auditar_festival(self, fest: Festival):
        print(f"--- Auditoria: Festival '{fest.nome}' ---")
        # número de ingressos vendidos
        vendidos = len(fest.ingressos)
        capacidade = fest.palco.capacidade
        print(f"Ingressos vendidos: {vendidos}")
        print(f"Capacidade do palco: {capacidade}")
        if vendidos <= capacidade:
            print("Status capacidade: OK")
        else:
            print("Status capacidade: EXCEDIDA")
        # pelo menos 1 funcionário?
        funcionarios = len(fest.equipe)
        print(f"Nº de funcionários: {funcionarios}")
        if funcionarios >= 1:
            print("Status equipe: OK")
        else:
            print("Status equipe: INSUFICIENTE")
        print(f"Relatório finalizado pelo Auditor {self.nome} (ID: {self.get_id()})")
    def __str__(self):
        return f"Auditor {self.nome} (ID: {self.get_id()})"

# -------------------------------------------------
# 11) Bloco de teste                              🡇
# -------------------------------------------------
if __name__ == "__main__":
    """
    • Crie 1 empresa, 2 festivais, clientes, equipe e auditor.
    • Venda ingressos, liste participantes, audite festivais.
    • Mostre saídas no console para validar implementações.
    """
    # criar empresa
    empresa = EmpresaEventos("ForróTech Eventos")
    # criar palcos
    palco_principal = Palco("Principal", capacidade=3)
    palco_secundario = Palco("São João", capacidade=2)

    # criar festivais
    fest1 = Festival("Arraiá do Código", date(2025, 9, 12), "Praça Central", palco_principal)
    fest2 = Festival("Forró do Dev", date(2025, 10, 3), "Clube 42", palco_secundario)

    empresa.adicionar_festival(fest1)
    empresa.adicionar_festival(fest2)

    # criar clientes
    alice = Cliente("Alice", "123.456.789-00", "alice@example.com")
    bob = Cliente("Bob", "987.654.321-11", "bob@example.com")
    carla = Cliente("Carla", "111.222.333-44", "carla@example.com")

    # criar funcionários
    joao = Funcionario("João", "000.111.222-33", cargo="Produtor", registro="F001")
    maria = Funcionario("Maria", "444.555.666-77", cargo="Técnico", registro="F002")

    # adicionar equipe ao festival
    fest1.adicionar_funcionario(joao)
    fest1.adicionar_funcionario(maria)

    # vender ingressos para fest1 (capacidade 3)
    ing1 = Ingresso("A001", "Pista", 50.0)
    ing2 = Ingresso("A002", "VIP", 120.0)
    ing3 = Ingresso("A003", "Pista", 50.0)
    ing4 = Ingresso("A004", "Pista", 50.0)  # excedente

    fest1.vender_ingresso(alice, ing1)
    fest1.vender_ingresso(bob, ing2)
    fest1.vender_ingresso(carla, ing3)
    # tentar vender além da capacidade
    fest1.vender_ingresso(alice, ing4)

    # listar clientes, equipe e ingressos do fest1
    print()
    fest1.listar_clientes()
    print()
    fest1.listar_equipe()
    print()
    fest1.listar_ingressos()
    print()

    # vender alguns para fest2 (capacidade 2) sem equipe
    ing5 = Ingresso("B001", "Pista", 40.0)
    ing6 = Ingresso("B002", "VIP", 100.0)
    fest2.vender_ingresso(alice, ing5)
    fest2.vender_ingresso(bob, ing6)

    # auditor
    auditor = Auditor("Emanoel")
    auditor.logar_entrada()
    print()
    auditor.auditar_festival(fest1)
    print()
    auditor.auditar_festival(fest2)

    # listar festivais da empresa
    print()
    empresa.listar_festivais()

    # mostrar ingressos dos clientes
    print()
    alice.listar_ingressos()
    bob.listar_ingressos()
    carla.listar_ingressos()
