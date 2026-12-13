---
type: "Dataset"
title: "Potencial Hidrico de Bolivia"
description: "Potencial Hidroenergético de Bolivia, GWh/Km/año, desarrollado en el estudio Planificación Energética Rural para Bolivia de 1990, elaborado por ENERGETICA. Dato publicado el 27 noviembre del 2017 por Viceministerio de Electricidad y Energías Alternativas del Ministerio de Energías."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.Potencial_Hidrico"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.Potencial_Hidrico)"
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
      es: "Potencial Hidrico de Bolivia"
    alt_label:
      - "mdenerg:Potencial_Hidrico"
      - "geobolivia_mdenerg.Potencial_Hidrico"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.Potencial_Hidrico/mdenerg:Potencial_Hidrico.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120557
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Potencial Hidrico de Bolivia

Potencial Hidroenergético de Bolivia, GWh/Km/año, desarrollado en el estudio Planificación Energética Rural para Bolivia de 1990, elaborado por ENERGETICA. Dato publicado el 27 noviembre del 2017 por Viceministerio de Electricidad y Energías Alternativas del Ministerio de Energías.

## Ficha técnica

- **Capa original:** `mdenerg:Potencial_Hidrico`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.Potencial_Hidrico`](https://archive.org/details/geobolivia_mdenerg.Potencial_Hidrico)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.Potencial_Hidrico) (`https://archive.org/details/geobolivia_mdenerg.Potencial_Hidrico`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
