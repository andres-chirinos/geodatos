---
type: "Dataset"
title: "predio_fcbf47ba"
description: "Capa vectorial abt:predio_fcbf47ba de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_fcbf47ba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_fcbf47ba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/metadata.json"
    title: "Metadatos de abt:predio_fcbf47ba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_fcbf47ba"
    alt_label:
      - "abt:predio_fcbf47ba"
      - "geodatosbolivia_abt_geo_abt_predio_fcbf47ba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_fcbf47ba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5399
      sha256: "5ecf44c5588b1c34d6326f9e07202611c532be884119a00b077f1683f8ec6f31"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_fcbf47ba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9924
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.664333, -17.673292, -63.63294, -17.640107]
---

# predio_fcbf47ba

Capa vectorial abt:predio_fcbf47ba de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_fcbf47ba`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_fcbf47ba`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_fcbf47ba)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-63.664333, -17.673292, -63.63294, -17.640107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_fcbf47ba) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_fcbf47ba`).
[^metadata]: Metadatos de abt:predio_fcbf47ba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_fcbf47ba/datapackage.json`).
