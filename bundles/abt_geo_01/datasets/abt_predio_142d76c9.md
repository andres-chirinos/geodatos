---
type: "Dataset"
title: "predio_142d76c9"
description: "Capa vectorial abt:predio_142d76c9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_142d76c9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_142d76c9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/metadata.json"
    title: "Metadatos de abt:predio_142d76c9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_142d76c9"
    alt_label:
      - "abt:predio_142d76c9"
      - "geodatosbolivia_abt_geo_abt_predio_142d76c9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_142d76c9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10857
      sha256: "e21d4154828f97d8ab6945f8dc66799d6217a34afb33978a4eb4d4d015ef3da9"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_142d76c9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20515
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.612129, -17.811299, -65.606402, -17.803483]
---

# predio_142d76c9

Capa vectorial abt:predio_142d76c9 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_142d76c9`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_142d76c9`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_142d76c9)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.612129, -17.811299, -65.606402, -17.803483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_142d76c9) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_142d76c9`).
[^metadata]: Metadatos de abt:predio_142d76c9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_142d76c9/datapackage.json`).
