---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia, 2020"
description: "muestra la localización referencial de las unidades educativas en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministerio de Educación, Deportes y…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mde.Unidades_Educativas_2020"
    title: "Ítem archivado en Archive.org (mde.Unidades_Educativas_2020)"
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
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia, 2020"
    alt_label:
      - "mde:Unidades_Educativas_2020"
      - "mde.Unidades_Educativas_2020"
  distributions:
    - ref: "https://archive.org/download/mde.Unidades_Educativas_2020/mde:Unidades_Educativas_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7726945
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia, 2020

muestra la localización referencial de las unidades educativas en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministerio de Educación, Deportes y Culturas hasta mayo del 2020.

## Ficha técnica

- **Capa original:** `mde:Unidades_Educativas_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mde.Unidades_Educativas_2020`](https://archive.org/details/mde.Unidades_Educativas_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mde.Unidades_Educativas_2020) (`https://archive.org/details/mde.Unidades_Educativas_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
