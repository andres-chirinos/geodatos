---
type: "Dataset"
title: "Cobertura Municipal de Energía Eléctrica, Bolivia 2016"
description: "Muestra el porcentaje de cobertura municipal de energía eléctrica en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a partir de los da…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdenerg.Cobertura_Electric_2016_Municipal"
    title: "Ítem archivado en Archive.org (mdenerg.Cobertura_Electric_2016_Municipal)"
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
      es: "Cobertura Municipal de Energía Eléctrica, Bolivia 2016"
    alt_label:
      - "mdenerg:Cobertura_Electric_2016_Municipal"
      - "mdenerg.Cobertura_Electric_2016_Municipal"
  distributions:
    - ref: "https://archive.org/download/mdenerg.Cobertura_Electric_2016_Municipal/mdenerg:Cobertura_Electric_2016_Municipal.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23116496
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cobertura Municipal de Energía Eléctrica, Bolivia 2016

Muestra el porcentaje de cobertura municipal de energía eléctrica en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a partir de los datos de número de usuarios de la categoría residencial enviados por las empresas distribuidoras a noviembre de 2016.

## Ficha técnica

- **Capa original:** `mdenerg:Cobertura_Electric_2016_Municipal`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdenerg.Cobertura_Electric_2016_Municipal`](https://archive.org/details/mdenerg.Cobertura_Electric_2016_Municipal)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdenerg.Cobertura_Electric_2016_Municipal) (`https://archive.org/details/mdenerg.Cobertura_Electric_2016_Municipal`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
