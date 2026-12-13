---
type: "Dataset"
title: "layer_areas_quemadas_2020_de5gq"
description: "Capa vectorial abt:layer_areas_quemadas_2020_de5gq de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/metadata.json"
    title: "Metadatos de abt:layer_areas_quemadas_2020_de5gq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_quemadas_2020_de5gq"
    alt_label:
      - "abt:layer_areas_quemadas_2020_de5gq"
      - "geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 174554978
      sha256: "e4c1380175e7bad33c16f800eb0ba8f929beb32b6542a2d0ae485f127800e6f9"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 443890832
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24330966
      sha256: "170311799f17be228926a97ba39bdd29b75c387371ff8d461b983b8a17f00e2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457467, -21.923981, -57.613119, -9.939011]
---

# layer_areas_quemadas_2020_de5gq

Capa vectorial abt:layer_areas_quemadas_2020_de5gq de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_quemadas_2020_de5gq`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 375
- **Extensión WGS84:** `[-69.457467, -21.923981, -57.613119, -9.939011]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2020_de5gq`).
[^metadata]: Metadatos de abt:layer_areas_quemadas_2020_de5gq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2020_de5gq/datapackage.json`).
