---
type: "Dataset"
title: "Alerta Metereológica en Provincias mes Agosto, Bolivia 2019"
description: "Muestra las 33 provincias de 4 departamentos, donde se pronostica el ingreso de un frente frío que ocasionará descensos bruscos de temperaturas (entre 9º C y 12º C) a ocurrir entre el 1 al 4 agosto 2019, originando un nivel de Amenaza Meteorológica NARANJA, información obtenida del Servicio Naciona…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddef.Provincia_FrenteFrio_31072019"
    title: "Ítem archivado en Archive.org (mddef.Provincia_FrenteFrio_31072019)"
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
      es: "Alerta Metereológica en Provincias mes Agosto, Bolivia 2019"
    alt_label:
      - "mddef:Provincia_FrenteFrio_31072019"
      - "mddef.Provincia_FrenteFrio_31072019"
  distributions:
    - ref: "https://archive.org/download/mddef.Provincia_FrenteFrio_31072019/mddef:Provincia_FrenteFrio_31072019.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5016825
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Alerta Metereológica en Provincias mes Agosto, Bolivia 2019

Muestra las 33 provincias de 4 departamentos, donde se pronostica el ingreso de un frente frío que ocasionará descensos bruscos de temperaturas (entre 9º C y 12º C) a ocurrir entre el 1 al 4 agosto 2019, originando un nivel de Amenaza Meteorológica NARANJA, información obtenida del Servicio Nacional de Meteorología e Hidrología a fecha 30 de julio del 2019.

## Ficha técnica

- **Capa original:** `mddef:Provincia_FrenteFrio_31072019`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddef.Provincia_FrenteFrio_31072019`](https://archive.org/details/mddef.Provincia_FrenteFrio_31072019)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddef.Provincia_FrenteFrio_31072019) (`https://archive.org/details/mddef.Provincia_FrenteFrio_31072019`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
