import json
from datetime import datetime
from pathlib import Path

def salvar_bronze(fonte: str, indicador: str, payload: list) -> Path:
    """ Salva o payload bruto, com metadados, em data/bronze/<fonte>/ <indicador>/dt_ingestao=<hoje> """
    agora = datetime.now()
    pasta = Path("data/bronze") / fonte / indicador / f"dt_ingestao={agora:%Y-%m-%d}"
    pasta.mkdir(parents=True, exist_ok=True)

    envelope = {
        "fonte": fonte,
        "indicador": indicador,
        "extraido_em": agora.isoformat(),
        "registros": len(payload),
        "payload": payload,
    }
    destino = pasta / "payload.json"
    destino.write_text(json.dumps(envelope, ensure_ascii=False, indent=2), encoding="utf-8")
    return destino