---
type: "Dataset"
title: "forest_3meu8faw"
description: "Capa vectorial abt:forest_3meu8faw de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_3meu8faw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_3meu8faw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/metadata.json"
    title: "Metadatos de abt:forest_3meu8faw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_3meu8faw"
    alt_label:
      - "abt:forest_3meu8faw"
      - "geodatosbolivia_abt_geo_abt_forest_3meu8faw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_3meu8faw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9083
      sha256: "501a666b5c9061641024d5c0af0e0a042ca2e82d8ceee4f7d1878aa4878a3568"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_3meu8faw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3904
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_3meu8faw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17292
      sha256: "dcce46a234783208305e90c1250ecb1b387ee43ce92ef226d88e1491f058871b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.218233, -17.686263, -63.20828, -17.67664]
---

# forest_3meu8faw

Capa vectorial abt:forest_3meu8faw de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:forest_3meu8faw`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_forest_3meu8faw`](https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_3meu8faw)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.218233, -17.686263, -63.20828, -17.67664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_3meu8faw) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_3meu8faw`).
[^metadata]: Metadatos de abt:forest_3meu8faw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_3meu8faw/datapackage.json`).
