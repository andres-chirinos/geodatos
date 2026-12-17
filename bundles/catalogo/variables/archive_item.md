---
type: "Variable"
title: "Identificador de Ítem en Archive.org (`archive_item`)"
description: "Identificador único del ítem en Internet Archive donde se preservan los archivos de la capa."
resource: "/datasets/datapackage.json#paquetes_archivados/archive_item"
tags:
  - "variable"
  - "contract-first"
  - "geodatos"
  - "TLP:CLEAR"
sources:
  - id: "contrato"
    resource: "/datasets/datapackage.json"
    title: "Data Package de índices tabulares de geodatos"
  - id: "concepto-archivo"
    resource: "/concepts/archivo-archive-org.md"
    title: "Preservación en Archive.org"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/concepts/archivo-archive-org.md"
---

# Identificador de Ítem en Archive.org (`archive_item`)

Vincula cada fila de [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato] con su URL pública `https://archive.org/details/<archive_item>` descrita en [Preservación en Archive.org](../concepts/archivo-archive-org.md).[^concepto-archivo]

El tipo físico de la columna reside únicamente en `/datasets/datapackage.json#paquetes_archivados/archive_item`.

[^contrato]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^concepto-archivo]: Preservación en Archive.org (`/concepts/archivo-archive-org.md`).
