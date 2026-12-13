---
type: "Dataset"
title: "predio_a04495fc"
description: "Capa vectorial abt:predio_a04495fc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a04495fc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a04495fc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/metadata.json"
    title: "Metadatos de abt:predio_a04495fc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_a04495fc"
    alt_label:
      - "abt:predio_a04495fc"
      - "geodatosbolivia_abt_geo_abt_predio_a04495fc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a04495fc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42548
      sha256: "01ae04e276f0df9392eb972af022e95f875aff8c498c1c02998e6670219468ec"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_a04495fc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109731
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.76462, -17.491023, -66.727995, -17.463046]
---

# predio_a04495fc

Capa vectorial abt:predio_a04495fc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_a04495fc`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_a04495fc`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a04495fc)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.76462, -17.491023, -66.727995, -17.463046]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_a04495fc) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_a04495fc`).
[^metadata]: Metadatos de abt:predio_a04495fc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_a04495fc/datapackage.json`).
