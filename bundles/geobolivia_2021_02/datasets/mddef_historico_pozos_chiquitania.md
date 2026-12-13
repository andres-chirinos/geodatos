---
type: "Dataset"
title: "Pozos Historicos Chiquitania"
description: "muestra la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddef.Historico_pozos_chiquitania"
    title: "Ítem archivado en Archive.org (geobolivia_mddef.Historico_pozos_chiquitania)"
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
      es: "Pozos Historicos Chiquitania"
    alt_label:
      - "mddef:Historico_pozos_chiquitania"
      - "geobolivia_mddef.Historico_pozos_chiquitania"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddef.Historico_pozos_chiquitania/mddef:Historico_pozos_chiquitania.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114699
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Pozos Historicos Chiquitania

muestra la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020.

## Ficha técnica

- **Capa original:** `mddef:Historico_pozos_chiquitania`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddef.Historico_pozos_chiquitania`](https://archive.org/details/geobolivia_mddef.Historico_pozos_chiquitania)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddef.Historico_pozos_chiquitania) (`https://archive.org/details/geobolivia_mddef.Historico_pozos_chiquitania`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
