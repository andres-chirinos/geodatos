---
type: "Dataset"
title: "Indicador Municipal Población: Tasa Anual Crecimiento Intercensal 2001-2012, Bolivia"
description: "Muestra la Tasa Anual de Crecimiento Intercensal 2001-2012 por municipio, elaborado en base a los datos del Censo 2012 del Instituto Nacional de Estadística por GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdpdd.indicadores_poblacion_censo2012"
    title: "Ítem archivado en Archive.org (mdpdd.indicadores_poblacion_censo2012)"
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
      es: "Indicador Municipal Población: Tasa Anual Crecimiento Intercensal 2001-2012, Bolivia"
    alt_label:
      - "mdpdd:indicadores_poblacion_censo2012"
      - "mdpdd.indicadores_poblacion_censo2012"
  distributions:
    - ref: "https://archive.org/download/mdpdd.indicadores_poblacion_censo2012/mdpdd:indicadores_poblacion_censo2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18444641
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indicador Municipal Población: Tasa Anual Crecimiento Intercensal 2001-2012, Bolivia

Muestra la Tasa Anual de Crecimiento Intercensal 2001-2012 por municipio, elaborado en base a los datos del Censo 2012 del Instituto Nacional de Estadística  por GeoBolivia.

## Ficha técnica

- **Capa original:** `mdpdd:indicadores_poblacion_censo2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.indicadores_poblacion_censo2012`](https://archive.org/details/mdpdd.indicadores_poblacion_censo2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.indicadores_poblacion_censo2012) (`https://archive.org/details/mdpdd.indicadores_poblacion_censo2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
