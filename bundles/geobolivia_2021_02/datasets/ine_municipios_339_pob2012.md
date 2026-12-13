---
type: "Dataset"
title: "Densidad de población por Municipios 2012"
description: "Representación de la densidad de población por municipios según resultados del CNPV 2012 – INE"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ine.municipios_339_pob2012"
    title: "Ítem archivado en Archive.org (ine.municipios_339_pob2012)"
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
      es: "Densidad de población por Municipios 2012"
    alt_label:
      - "ine:municipios_339_pob2012"
      - "ine.municipios_339_pob2012"
  distributions:
    - ref: "https://archive.org/download/ine.municipios_339_pob2012/ine:municipios_339_pob2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25208863
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Densidad de población por Municipios 2012

Representación de la densidad de población por municipios según resultados del CNPV 2012 – INE

## Ficha técnica

- **Capa original:** `ine:municipios_339_pob2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ine.municipios_339_pob2012`](https://archive.org/details/ine.municipios_339_pob2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ine.municipios_339_pob2012) (`https://archive.org/details/ine.municipios_339_pob2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
