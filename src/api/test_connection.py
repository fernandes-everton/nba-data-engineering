from nba_api.stats.static import players
import json

nba_players = players.get_players()

print("=== Teste de Conexão NBA API ===\n")

print(f"Total de jogadores encontrados: {len(nba_players)}\n")  # Imprime o total de jogadores encontrados

print("Primeiros 5 jogadores retornados:")
print(json.dumps(nba_players[:5], indent=2, ensure_ascii=False))  # Imprime os primeiros 5 jogadores retornados
