---
type: "Dataset"
title: "Cuencas Pedagógicas a nivel Bolivia 2017"
description: "Localización de las 13 cuencas pedagógicas del Programa Intercultural de Cuencas Pedagógicas se encuentra enmarcado el Plan Nacional de Cuencas (PNC), dato proporcionado por el Viceministerio de Recursos Hídricos y Riego, escala 1:100.000"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.Proyecto_Cuencas_Pedagogicas"
    title: "Ítem archivado en Archive.org (mdmaya.Proyecto_Cuencas_Pedagogicas)"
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
      es: "Cuencas Pedagógicas a nivel Bolivia 2017"
    alt_label:
      - "mdmaya:Proyecto_Cuencas_Pedagogicas"
      - "mdmaya.Proyecto_Cuencas_Pedagogicas"
  distributions:
    - ref: "https://archive.org/download/mdmaya.Proyecto_Cuencas_Pedagogicas/mdmaya:Proyecto_Cuencas_Pedagogicas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 346583
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuencas Pedagógicas a nivel Bolivia 2017

Localización de las 13 cuencas pedagógicas del Programa Intercultural de Cuencas Pedagógicas se encuentra enmarcado el Plan Nacional de Cuencas (PNC), dato proporcionado por el Viceministerio de Recursos Hídricos y Riego, escala 1:100.000

## Ficha técnica

- **Capa original:** `mdmaya:Proyecto_Cuencas_Pedagogicas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.Proyecto_Cuencas_Pedagogicas`](https://archive.org/details/mdmaya.Proyecto_Cuencas_Pedagogicas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.Proyecto_Cuencas_Pedagogicas) (`https://archive.org/details/mdmaya.Proyecto_Cuencas_Pedagogicas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
