---
type: "Dataset"
title: "Puentes de la red vial fundamental de Bolivia, 2012"
description: "ubicación de puentes que forman parte de la red vial fundamental del país, construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Dato de la ABC 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abc.puestes_abc_2012"
    title: "Ítem archivado en Archive.org (geobolivia_abc.puestes_abc_2012)"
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
      es: "Puentes de la red vial fundamental de Bolivia, 2012"
    alt_label:
      - "abc:puestes_abc_2012"
      - "geobolivia_abc.puestes_abc_2012"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abc.puestes_abc_2012/abc:puestes_abc_2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 309952
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puentes de la red vial fundamental de Bolivia, 2012

ubicación de puentes que forman parte de la red vial fundamental del país, construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Dato de la ABC 2012

## Ficha técnica

- **Capa original:** `abc:puestes_abc_2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abc.puestes_abc_2012`](https://archive.org/details/geobolivia_abc.puestes_abc_2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abc.puestes_abc_2012) (`https://archive.org/details/geobolivia_abc.puestes_abc_2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
