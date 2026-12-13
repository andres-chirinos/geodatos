---
type: "Dataset"
title: "predio_c78ce499"
description: "Capa vectorial abt:predio_c78ce499 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c78ce499"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c78ce499)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/metadata.json"
    title: "Metadatos de abt:predio_c78ce499 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_c78ce499"
    alt_label:
      - "abt:predio_c78ce499"
      - "geodatosbolivia_abt_geo_abt_predio_c78ce499"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_c78ce499/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5766
      sha256: "b5a9fc106a222e7ddaedbdec479a8cf126490ec5add99f73c58c6d82443783c2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_c78ce499/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4986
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.345459, -18.993064, -65.335521, -18.989249]
---

# predio_c78ce499

Capa vectorial abt:predio_c78ce499 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_c78ce499`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_c78ce499`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c78ce499)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.345459, -18.993064, -65.335521, -18.989249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c78ce499) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c78ce499`).
[^metadata]: Metadatos de abt:predio_c78ce499 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c78ce499/datapackage.json`).
