---
type: "Dataset"
title: "Mapa de ubicación de Estación y Control en Bolivia, Julio 2020"
description: "Este Mapa muestra las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020"
    title: "Ítem archivado en Archive.org (geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020)"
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
      es: "Mapa de ubicación de Estación y Control en Bolivia, Julio 2020"
    alt_label:
      - "ViasBolivia:EST_DE_CONTROL_O_TRANS_2020"
      - "geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020/ViasBolivia:EST_DE_CONTROL_O_TRANS_2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4008
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de ubicación de Estación y Control en Bolivia, Julio 2020

Este Mapa muestra las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia.

## Ficha técnica

- **Capa original:** `ViasBolivia:EST_DE_CONTROL_O_TRANS_2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020`](https://archive.org/details/geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020) (`https://archive.org/details/geobolivia_ViasBolivia.EST_DE_CONTROL_O_TRANS_2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
