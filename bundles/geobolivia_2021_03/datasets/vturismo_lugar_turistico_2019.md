---
type: "Dataset"
title: "Lugares Turísticos de Bolivia, 2019"
description: "Muestra la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, entre otros, Informaci…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_vturismo.Lugar_Turistico_2019"
    title: "Ítem archivado en Archive.org (geobolivia_vturismo.Lugar_Turistico_2019)"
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
      es: "Lugares Turísticos de Bolivia, 2019"
    alt_label:
      - "vturismo:Lugar_Turistico_2019"
      - "geobolivia_vturismo.Lugar_Turistico_2019"
  distributions:
    - ref: "https://archive.org/download/geobolivia_vturismo.Lugar_Turistico_2019/vturismo:Lugar_Turistico_2019.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8449
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Lugares Turísticos de Bolivia, 2019

Muestra la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, entre otros, Información actualizada a diciembre del 2019.

## Ficha técnica

- **Capa original:** `vturismo:Lugar_Turistico_2019`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_vturismo.Lugar_Turistico_2019`](https://archive.org/details/geobolivia_vturismo.Lugar_Turistico_2019)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_vturismo.Lugar_Turistico_2019) (`https://archive.org/details/geobolivia_vturismo.Lugar_Turistico_2019`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
