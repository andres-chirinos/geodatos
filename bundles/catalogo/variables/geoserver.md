---
type: "Variable"
title: "Clave de Geoservidor (`geoserver`)"
description: "Identificador lógico del servidor geográfico proveedor en los índices tabulares de geodatos."
resource: "/datasets/datapackage.json#paquetes_archivados/geoserver"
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
    resource: "/classifications/geoservidores_bolivia.md"
    title: "Clasificador de Geoservidores de Bolivia"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "dct:conformsTo"
      path: "/classifications/geoservidores_bolivia.md"
    - predicate: "skos:exactMatch"
      path: "/classifications/geoservidores_bolivia.md"
---

# Clave de Geoservidor (`geoserver`)

Identifica al geoservidor institucional origen en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato]. Su dominio de valores válidos se rige por [Clasificador de Geoservidores de Bolivia](../classifications/geoservidores_bolivia.md).[^clasificador]

El tipo físico de la columna reside únicamente en `/datasets/datapackage.json#paquetes_archivados/geoserver`.

[^contrato]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^clasificador]: Clasificador de Geoservidores de Bolivia (`/classifications/geoservidores_bolivia.md`).
