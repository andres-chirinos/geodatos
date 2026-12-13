---
type: "Dataset"
title: "Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018"
description: "Localiza los Sistemas Termosolares (STS) calentadores de agua en Unidades Educativas y Postas de Salud del Área Rural de La Paz y Oruro. Información obtenida del Programa Electricidad para Vivir con Dignidad (PEVD) del Ministerio de Energías y actualizado a 15 de junio del 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.termosolar_sistema"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.termosolar_sistema)"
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
      es: "Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018"
    alt_label:
      - "mdenerg:termosolar_sistema"
      - "geobolivia_mdenerg.termosolar_sistema"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.termosolar_sistema/mdenerg:termosolar_sistema.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33343
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018

Localiza  los Sistemas Termosolares (STS) calentadores de agua en Unidades Educativas y Postas de Salud del Área Rural de La Paz y Oruro.  Información obtenida del Programa Electricidad para Vivir con Dignidad (PEVD) del Ministerio de Energías y actualizado a 15 de junio del 2018.

## Ficha técnica

- **Capa original:** `mdenerg:termosolar_sistema`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.termosolar_sistema`](https://archive.org/details/geobolivia_mdenerg.termosolar_sistema)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.termosolar_sistema) (`https://archive.org/details/geobolivia_mdenerg.termosolar_sistema`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
