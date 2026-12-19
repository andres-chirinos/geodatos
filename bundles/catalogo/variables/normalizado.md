---
type: "Variable"
title: "Indicador de Normalización (`normalizado`)"
description: "Bandera booleana que indica si el paquete cuenta con GeoParquet normalizado en EPSG:4326 y perfil Data Package."
resource: "/datasets/datapackage.json#paquetes_archivados/normalizado"
tags:
  - "variable"
  - "contract-first"
  - "geodatos"
  - "TLP:CLEAR"
sources:
  - id: "contrato"
    resource: "/datasets/datapackage.json"
    title: "Data Package de índices tabulares de geodatos"
  - id: "regla-norm"
    resource: "/rules/normalizacion-geoparquet.md"
    title: "Regla de Normalización a GeoParquet"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "dct:conformsTo"
      path: "/classifications/motivos_omision_normalizacion.md"
    - predicate: "skos:related"
      path: "/rules/normalizacion-geoparquet.md"
---

# Indicador de Normalización (`normalizado`)

Indica en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato] si la capa completó la [Regla de Normalización a GeoParquet](../rules/normalizacion-geoparquet.md).[^regla-norm] Cuando es falso, el motivo se registra conforme a [Motivos de Omisión en Normalización](../classifications/motivos_omision_normalizacion.md).

El tipo físico de la columna reside únicamente en `/datasets/datapackage.json#paquetes_archivados/normalizado`.

[^contrato]: Data Package de índices tabulares de geodatos (`/datasets/datapackage.json`).
[^regla-norm]: Regla de Normalización a GeoParquet (`/rules/normalizacion-geoparquet.md`).
