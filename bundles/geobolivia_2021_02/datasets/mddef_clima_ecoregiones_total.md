---
type: "Dataset"
title: "Ecorregiones Pronóstico del Tiempo, Bolivia 2020"
description: "Muestra las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septiembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddef.Clima_Ecoregiones_Total"
    title: "Ítem archivado en Archive.org (mddef.Clima_Ecoregiones_Total)"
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
      es: "Ecorregiones Pronóstico del Tiempo, Bolivia 2020"
    alt_label:
      - "mddef:Clima_Ecoregiones_Total"
      - "mddef.Clima_Ecoregiones_Total"
  distributions:
    - ref: "https://archive.org/download/mddef.Clima_Ecoregiones_Total/mddef:Clima_Ecoregiones_Total.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7040870
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ecorregiones Pronóstico del Tiempo, Bolivia 2020

Muestra las coberturas de las ecorregiones para ser aplicado para el pronóstico del tiempo en el territorio nacional, estas son: Altiplano, Cordillera, Valles, Chaco, Chiquitania, Yungas, Subandino, Norte Integrado, información obtenida del Viceministerio de Defensa Civil a septiembre del 2020.

## Ficha técnica

- **Capa original:** `mddef:Clima_Ecoregiones_Total`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddef.Clima_Ecoregiones_Total`](https://archive.org/details/mddef.Clima_Ecoregiones_Total)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddef.Clima_Ecoregiones_Total) (`https://archive.org/details/mddef.Clima_Ecoregiones_Total`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
