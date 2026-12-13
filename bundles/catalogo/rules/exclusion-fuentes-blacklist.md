---
type: "Rule"
title: "Regla de Exclusión de Fuentes (Blacklist)"
description: "Lista explícita de geoservidores excluidos del archivado automatizado."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/blacklist.json"
    title: "Lista de exclusión de geoservidores (archivar/blacklist.json)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/classifications/geoservidores_bolivia.md"
---

# Regla de Exclusión de Fuentes (Blacklist)

Los geoservidores declarados en `archivar/blacklist.json` (`bits.bo`, `igm.geoidee`) se excluyen automáticamente del proceso de archivado aunque figuren en el inventario histórico de descubrimiento.[^codigo-regla]

[^codigo-regla]: Lista de exclusión de geoservidores (archivar/blacklist.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/blacklist.json`).
