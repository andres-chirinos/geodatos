---
type: "Dataset"
title: "Riesgo de Sequía Pozos de Agua, Bolivia 2020"
description: "muestra los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddef.Riesgo_pozos"
    title: "Ítem archivado en Archive.org (geobolivia_mddef.Riesgo_pozos)"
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
      es: "Riesgo de Sequía Pozos de Agua, Bolivia 2020"
    alt_label:
      - "mddef:Riesgo_pozos"
      - "geobolivia_mddef.Riesgo_pozos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddef.Riesgo_pozos/mddef:Riesgo_pozos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5216330
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Riesgo de Sequía Pozos de Agua, Bolivia 2020

muestra los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020.

## Ficha técnica

- **Capa original:** `mddef:Riesgo_pozos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddef.Riesgo_pozos`](https://archive.org/details/geobolivia_mddef.Riesgo_pozos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddef.Riesgo_pozos) (`https://archive.org/details/geobolivia_mddef.Riesgo_pozos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
