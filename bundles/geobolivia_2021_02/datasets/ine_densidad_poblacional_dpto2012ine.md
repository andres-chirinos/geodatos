---
type: "Dataset"
title: "Densidad Poblacional por Departamento según Censo 2012, Bolivia"
description: "Muestra la densidad poblacional por departamento, se refiere al número medio de sujetos que residen en un kilómetro cuadrado de territorio. Bolivia registro 9.3 habitantes por Km2, los departamentos con mayor densidad poblacional son: Cochabamba, La Paz, Tarija y Oruro; mientras que Potosí, Santa C…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ine.Densidad_Poblacional_Dpto2012ine"
    title: "Ítem archivado en Archive.org (ine.Densidad_Poblacional_Dpto2012ine)"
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
      es: "Densidad Poblacional por Departamento según Censo 2012, Bolivia"
    alt_label:
      - "ine:Densidad_Poblacional_Dpto2012ine"
      - "ine.Densidad_Poblacional_Dpto2012ine"
  distributions:
    - ref: "https://archive.org/download/ine.Densidad_Poblacional_Dpto2012ine/ine:Densidad_Poblacional_Dpto2012ine.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4567160
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Densidad Poblacional por Departamento según Censo 2012, Bolivia

Muestra la densidad poblacional por departamento, se refiere al número medio de sujetos que residen en un kilómetro cuadrado de territorio. Bolivia registro 9.3 habitantes por Km2, los departamentos con mayor densidad poblacional son: Cochabamba, La Paz, Tarija y Oruro; mientras que Potosí, Santa Cruz, Beni y Pando tienen la menor. Información obtenida del Instituto Nacional de Estadística a junio 2019.

## Ficha técnica

- **Capa original:** `ine:Densidad_Poblacional_Dpto2012ine`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ine.Densidad_Poblacional_Dpto2012ine`](https://archive.org/details/ine.Densidad_Poblacional_Dpto2012ine)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ine.Densidad_Poblacional_Dpto2012ine) (`https://archive.org/details/ine.Densidad_Poblacional_Dpto2012ine`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
