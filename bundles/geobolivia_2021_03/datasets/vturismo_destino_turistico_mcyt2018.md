---
type: "Dataset"
title: "15 Destinos Turísticos de Bolivia 2019"
description: "Localización de los 15 destinos turísticos del Estado Plurinacional de Bolivia, es una política del Ministerio de Culturas y Turismo, promocionar y dar a conocer los 15 destinos que no solo se refieren a lugares geográficos, sino que abarcan pueblos, comunidades, costumbres y caminos que los rodean…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/vturismo.Destino_Turistico_MCyT2018"
    title: "Ítem archivado en Archive.org (vturismo.Destino_Turistico_MCyT2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "15 Destinos Turísticos de Bolivia 2019"
    alt_label:
      - "vturismo:Destino_Turistico_MCyT2018"
      - "vturismo.Destino_Turistico_MCyT2018"
  distributions:
    - ref: "https://archive.org/download/vturismo.Destino_Turistico_MCyT2018/vturismo:Destino_Turistico_MCyT2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5173
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# 15 Destinos Turísticos de Bolivia 2019

Localización de los 15 destinos turísticos del Estado Plurinacional de Bolivia, es una política del Ministerio de Culturas y Turismo, promocionar y dar a conocer los 15 destinos  que no solo se refieren a lugares geográficos, sino que abarcan pueblos, comunidades, costumbres y caminos que los rodean.  Información obtenida del Ministerio de Culturas y Turismo, actualizada hasta enero del 2019.

## Ficha técnica

- **Capa original:** `vturismo:Destino_Turistico_MCyT2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`vturismo.Destino_Turistico_MCyT2018`](https://archive.org/details/vturismo.Destino_Turistico_MCyT2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (vturismo.Destino_Turistico_MCyT2018) (`https://archive.org/details/vturismo.Destino_Turistico_MCyT2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
