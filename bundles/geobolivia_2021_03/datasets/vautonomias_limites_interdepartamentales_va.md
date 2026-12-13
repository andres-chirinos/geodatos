---
type: "Dataset"
title: "Límites Interdepartamentales Actualizados, Bolivia 2020"
description: "Muestra los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con Oruro, Oruro con Pot…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_vAutonomias.Limites_Interdepartamentales_VA"
    title: "Ítem archivado en Archive.org (geobolivia_vAutonomias.Limites_Interdepartamentales_VA)"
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
      es: "Límites Interdepartamentales Actualizados, Bolivia 2020"
    alt_label:
      - "vAutonomias:Limites_Interdepartamentales_VA"
      - "geobolivia_vAutonomias.Limites_Interdepartamentales_VA"
  distributions:
    - ref: "https://archive.org/download/geobolivia_vAutonomias.Limites_Interdepartamentales_VA/vAutonomias:Limites_Interdepartamentales_VA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1158096
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Límites Interdepartamentales Actualizados, Bolivia 2020

Muestra los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con Oruro, Oruro con Potosí, Tarija con Chuquisaca. Información proporcionada por el Viceministerio de Autonomías que es parte del Ministerio de la Presidencia en fecha julio 2020.

## Ficha técnica

- **Capa original:** `vAutonomias:Limites_Interdepartamentales_VA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_vAutonomias.Limites_Interdepartamentales_VA`](https://archive.org/details/geobolivia_vAutonomias.Limites_Interdepartamentales_VA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_vAutonomias.Limites_Interdepartamentales_VA) (`https://archive.org/details/geobolivia_vAutonomias.Limites_Interdepartamentales_VA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
