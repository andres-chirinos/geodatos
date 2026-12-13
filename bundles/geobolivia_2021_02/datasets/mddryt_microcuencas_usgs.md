---
type: "Dataset"
title: "Microcuencas USGS"
description: "Microcuencas elaboradas por el Servicio Geológico de los Estados Unidos (USGS) Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Microcuencas_USGS"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Microcuencas_USGS)"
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
      es: "Microcuencas USGS"
    alt_label:
      - "mddryt:Microcuencas_USGS"
      - "geobolivia_mddryt.Microcuencas_USGS"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Microcuencas_USGS/mddryt:Microcuencas_USGS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3147173
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Microcuencas USGS

Microcuencas elaboradas por el Servicio Geológico de los Estados Unidos (USGS) Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `mddryt:Microcuencas_USGS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Microcuencas_USGS`](https://archive.org/details/geobolivia_mddryt.Microcuencas_USGS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Microcuencas_USGS) (`https://archive.org/details/geobolivia_mddryt.Microcuencas_USGS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
