---
type: "Variable"
title: "Código EPSG (`epsg`)"
description: "Código numérico del sistema de referencia de coordenadas asociado a una capa vectorial."
resource: "/datasets/datapackage.json#paquetes_archivados/epsg"
tags:
  - "variable"
  - "contract-first"
  - "geodatos"
  - "TLP:CLEAR"
sources:
  - id: "contrato"
    resource: "/datasets/datapackage.json"
    title: "Data Package de índices tabulares de geodatos"
  - id: "clasificador"
    resource: "/classifications/sistemas_referencia_bolivia.md"
    title: "Sistemas de Referencia Espacial de Bolivia (EPSG)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "dct:conformsTo"
      path: "/classifications/sistemas_referencia_bolivia.md"
    - predicate: "skos:exactMatch"
      path: "/classifications/sistemas_referencia_bolivia.md"
---

# Código EPSG (`epsg`)

Registra el sistema de referencia espacial de cada capa en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato]. Los códigos esperados para Bolivia se documentan en [Sistemas de Referencia Espacial de Bolivia](../classifications/sistemas_referencia_bolivia.md).[^clasificador]

El tipo físico de la columna reside únicamente en `/datasets/datapackage.json#paquetes_archivados/epsg`.

[^contrato]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^clasificador]: Sistemas de Referencia Espacial de Bolivia (EPSG) (`/classifications/sistemas_referencia_bolivia.md`).
