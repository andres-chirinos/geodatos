---
type: "Dataset"
title: "Hogares con Servicio de Electricidad 2011, Bolivia"
description: "Muestra el porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, los de mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ine.Hogar_Electricidad2011"
    title: "Ítem archivado en Archive.org (ine.Hogar_Electricidad2011)"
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
      es: "Hogares con Servicio de Electricidad 2011, Bolivia"
    alt_label:
      - "ine:Hogar_Electricidad2011"
      - "ine.Hogar_Electricidad2011"
  distributions:
    - ref: "https://archive.org/download/ine.Hogar_Electricidad2011/ine:Hogar_Electricidad2011.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3944731
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Hogares con Servicio de Electricidad 2011, Bolivia

Muestra el porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, los de mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011

## Ficha técnica

- **Capa original:** `ine:Hogar_Electricidad2011`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ine.Hogar_Electricidad2011`](https://archive.org/details/ine.Hogar_Electricidad2011)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ine.Hogar_Electricidad2011) (`https://archive.org/details/ine.Hogar_Electricidad2011`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
