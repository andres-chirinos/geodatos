---
type: "Dataset"
title: "Red Hidrometrica 2017"
description: "La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN). Dato actualizado a 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_snhn.red_hidro_2017"
    title: "Ítem archivado en Archive.org (geobolivia_snhn.red_hidro_2017)"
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
      es: "Red Hidrometrica 2017"
    alt_label:
      - "snhn:red_hidro_2017"
      - "geobolivia_snhn.red_hidro_2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_snhn.red_hidro_2017/snhn:red_hidro_2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37563
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red Hidrometrica 2017

La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN). Dato actualizado a 2016.

## Ficha técnica

- **Capa original:** `snhn:red_hidro_2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_snhn.red_hidro_2017`](https://archive.org/details/geobolivia_snhn.red_hidro_2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_snhn.red_hidro_2017) (`https://archive.org/details/geobolivia_snhn.red_hidro_2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
